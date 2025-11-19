# Improved.Bart <- function(train.x, train.y, type, test.x, test.y, B) {
add <- function(train.x, train.y, r,numtree,numburn,numiterafterburn,alpha,beta,k,q,nu,B) {
  type <- 'regress'
  library(bartMachine)
  train.size <- dim(train.x)[1]
  p <- dim(train.x)[2]
  # test.size <- dim(test.x)[1]
  # intern.pred <- matrix(0, test.size, B)
  if (type == 'regress') {
    # regression case
    ## using marginal correlation to sort variables in descending order
    norm.x <-
      scale(train.x, center = T, scale = T) / sqrt(train.size)
    marg.corr <- abs(t(norm.x) %*% train.y)
    marg.corr[is.na(marg.corr)] <- 0
    weights <- marg.corr / sum(marg.corr)
    modelist <- list()
    feaindlist <- list()
    
    for (b in 1:B) {
      fea.ind <- sample(p,
                        floor(r * p),
                        replace = F,
                        prob = weights)
      newtrain.x <- train.x[, fea.ind]
      # newtest.x <- test.x[, fea.ind]
      small.bart <- bartMachine(
        data.frame(newtrain.x),
        as.numeric(train.y),
        num_trees = numtree,
        num_burn_in = numburn,
        num_iterations_after_burn_in = numiterafterburn,
        alpha = alpha, beta = beta, k = k, q = q, nu = nu,
        verbose = F,
        mem_cache_for_speed = F,
        replace_missing_data_with_x_j_bar = T
      )
      feaindlist <- c(feaindlist, list(fea.ind))
      modelist <- c(modelist, list(small.bart))
      # pred.obj <-
      #   bart_predict_for_test_data(small.bart,
      #                              data.frame(newtest.x),
      #                              as.numeric(test.y))
      # intern.pred[, b] <- pred.obj$y_hat
    }
    # res <- apply(intern.pred, 1, mean)
    ModAndInd <- list()
    ModAndInd <- c(ModAndInd,list(modelist))
    ModAndInd <- c(ModAndInd,list(feaindlist))
    
  } else {
  
  }
  return(ModAndInd)
}