add <- function(train.x, train.y, r,numtree,numburn,numiterafterburn,alpha,beta,k,q,nu,B) {
  ### sort variables first and randomly sample some of them to implement prediction (totlly execute B times)
  # transform label to {0,1}
  n <- dim(train.x)[1]
  p <- dim(train.x)[2]

  y <- rep(0,n)
  for (i in 1:n){
    if (train.y[i] == 1){
      train.y[i] <- 1
    } else{
      train.y[i] <- 0
    }
  }
  library(bartMachine)
  train.size <- dim(train.x)[1]
# test.size <- dim(test.x)[1]
# intern.pred <- matrix(0, test.size, B)
  type <- 'class'
  if (type == 'regress') {} else {
    ### classification case
    ind1 <- train.y == 1 # indices for samples in class 1
    n1 <- sum(ind1)
    n0 <- train.size - n1
    weights <- rep(0, p)
    
    for (j in 1:p) {
      weights[j] <-
        (n1 * mean(as.numeric(train.x[ind1, j])) - n0 * mean(as.numeric(train.x[!ind1, j]))) / sd(as.numeric(train.x[, j]))
    }
    weights <- abs(weights) / sum(abs(weights))
    modelist <- list()
    feaindlist <- list()
    
    for (b in 1:B) {
      
      fea.ind <- sample(p,
                        floor(r * p),
                        replace = F,
                        prob = weights)
      
      newtrain.x <- train.x[, fea.ind]
      #newtest.x <- test.x[, fea.ind]
      small.bart <- bartMachine(
        data.frame(newtrain.x),
        factor(train.y),
        num_trees = numtree,
        num_burn_in = numburn,
        num_iterations_after_burn_in = numiterafterburn,
        alpha = alpha, beta = beta, k = k, q = q, nu = nu,
        verbose = F,
        mem_cache_for_speed = F
      )
      feaindlist <- c(feaindlist, list(fea.ind))
      modelist <- c(modelist, list(small.bart))
      
    }
    
    ModAndInd <- list()
    ModAndInd <- c(ModAndInd,list(modelist))
    ModAndInd <- c(ModAndInd,list(feaindlist))
  }
  return(ModAndInd)
}