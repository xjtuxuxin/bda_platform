predict <- function(modelist,ind,test.x,  B) {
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
      pred.obj <-
        bart_predict_for_test_data(model,
                                    data.frame(newtest.x),
                                    factor(y))
      intern.pred[, b] <-
        as.numeric(as.character(pred.obj$y_hat))
    }
    vote <- matrix(0, test.size, 2)
    for (i in 1:test.size) {
      vote[i, 1] <- sum(intern.pred[i, ] == 1)
      vote[i, 2] <- sum(intern.pred[i, ] != 1)
    }
    new.label <- rep(0, test.size)
    for (i in 1:test.size) {
      if (vote[i, 1] >= vote[i, 2]) {
        new.label[i] <- 1
      } else{
        new.label[i] <- 0
      }
    }
    res <- new.label
 
  return(res)
}
