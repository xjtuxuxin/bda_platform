import os

import ConfigSpace
import ConfigSpace.hyperparameters as CSH
import hpbandster.core.nameserver as hpns
import numpy as np
from hpbandster.core.result import json_result_logger
from hpbandster.core.worker import Worker
from hpbandster.optimizers.bohb import BOHB
from sklearn.model_selection import cross_validate

_runid = "BOHB_CV"


class BohbCV:

    def __init__(self, model, single_param_list, X, y, parameters, resource_param, scoring=None, cv=3, min_budget=3,
                 max_budget=81, eta=3,
                 working_dir="./bohb_workspace/", *args, **kwargs):
        # Make sure the working directory exists
        os.makedirs(working_dir, exist_ok=True)

        # Generate a configspace from the given parameters
        config_space = generate_configspace(parameters)

        # Start a local nameserver for communication
        self.NS = hpns.NameServer(run_id=_runid, host="127.0.0.1", working_directory=working_dir)
        ns_host, ns_port = self.NS.start()

        self.best_estimator_ = None
        self.estimator = model
        self.X = X
        self.y = y
        self.single_param_list = single_param_list
        # Define the worker
        worker = WrapWorker(self.estimator, single_param_list, X, y, resource_param, scoring, cv,
                            nameserver=ns_host,
                            nameserver_port=ns_port, run_id=_runid, *args, **kwargs)
        worker.run(background=True)

        # Enable live logging so a run can be canceled at any time and we can still recover the results
        result_logger = json_result_logger(directory=working_dir, overwrite=True)

        # Optimization
        self.resource_param = resource_param
        self.bohb = BOHB(configspace=config_space,
                         working_directory=working_dir,
                         run_id=_runid,
                         eta=eta, min_budget=min_budget, max_budget=max_budget,
                         host=ns_host,
                         nameserver=ns_host,
                         nameserver_port=ns_port,
                         ping_interval=3600,
                         result_logger=result_logger
                         )

    def fit(self, n_iterations=None):
        if n_iterations is None:
            n_iterations = -int(np.log(self.bohb.min_budget / self.bohb.max_budget) / np.log(self.bohb.eta)) + 1
        res = self.bohb.run(n_iterations)
        # Clean up
        self.bohb.shutdown(shutdown_workers=True)
        self.NS.shutdown()

        # Best found config
        # run_results = hpres.logged_results_to_HB_result(working_dir)
        run_results = res
        id2config = run_results.get_id2config_mapping()
        incumbent = res.get_incumbent_id()

        best_config = self.single_param_list
        for item in id2config[incumbent]['config']:
            best_config[item] = id2config[incumbent]['config'][item]
        best_config[self.resource_param] = int(self.bohb.max_budget)
        model = self.estimator.__class__(**best_config)
        model_fit = model.fit(self.X, self.y)

        print('Best found configuration:', id2config[incumbent]['config'])
        print('A total of %i unique configurations where sampled.' % len(id2config.keys()))
        print('A total of %i runs where executed.' % len(res.get_all_runs()))
        self.best_estimator_ = model_fit
        return model_fit


class WrapWorker(Worker):

    def __init__(self, model, single_param_list, train_data, train_y, resource_param, scoring=None, cv=3, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.estimator = model
        self.single_param_list = single_param_list
        self.train_data = train_data
        self.train_y = train_y
        self.resource_param = resource_param
        self.scoring = scoring
        self.cv = cv

    def compute(self, config, budget, **kwargs):
        for item in self.single_param_list:
            config[item] = self.single_param_list[item]
        config[self.resource_param] = int(budget)
        model = self.estimator.__class__(**config)

        validation_loss = self.train_and_validate(model)

        return {
            "loss": validation_loss,
            "info": {}  # no interesting information to store here
        }

    def train_and_validate(self, model):
        score = cross_validate(estimator=model, X=self.train_data, y=self.train_y, cv=self.cv,
                               scoring=self.scoring)
        print(1 - score['test_score'].mean())
        return 1 - score['test_score'].mean()


def generate_configspace(parameters):
    config_space = ConfigSpace.ConfigurationSpace()

    types = {
        int: CSH.UniformIntegerHyperparameter,
        float: CSH.UniformFloatHyperparameter,
        list: CSH.CategoricalHyperparameter
    }

    for parameter_name in parameters:
        attrs = parameters[parameter_name]
        param_type = attrs["type"]
        del attrs["type"]
        attrs["log"] = False
        if param_type == list:
            del attrs["log"]

        config_space.add_hyperparameter(types[param_type](
            parameter_name,
            **attrs
        ))

    return config_space