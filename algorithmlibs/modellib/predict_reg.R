predict_reg <- function(modelist,ind,test.x,B) {
  # transform label to {0,1}
  n <- dim(test.x)[1]
  p <- dim(test.x)[2] 
  y <- rep(0,n)
  # for (i in 1:n){
  #   if (test.y[i] == 1){
  #     y[i] <- 1
  #   } else{
  #     y[i] <- 0
  #   }
  # }
  test.size <- dim(test.x)[1]
  intern.pred <- matrix(0, test.size, B)
  
  
  for (b in 1:B) {
    
    
    feaind <- ind[[b]]
    model <- modelist[[b]]
    
    newtest.x <- test.x[, feaind]
    
    
   # pred.obj <-
    #  bart_predict_for_test_data(small.bart,
     #                            data.frame(newtest.x),
      #                           as.numeric(test.y))
    #intern.pred[, b] <- pred.obj$y_hat
    
    
     pred.obj <-
       bart_predict_for_test_data(model,
                                  data.frame(newtest.x),
                                  factor(y))
     intern.pred[, b] <- pred.obj$y_hat
  }
  res <- apply(intern.pred, 1, mean)
  
  return(res)
}
