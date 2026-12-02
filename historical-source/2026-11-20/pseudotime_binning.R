make_bins <- function(d,scope) {
  if(nrow(d)<20L || length(unique(d$Pseudotime))<2L)return(NULL)
  d$PT01<-(d$Pseudotime-min(d$Pseudotime))/diff(range(d$Pseudotime))
  d$Bin<-pmin(20L,1L+floor(20*d$PT01))
  do.call(rbind,lapply(GENES,function(gene){
    if(all(!is.finite(d[[gene]]))) return(data.frame(Scope=scope,Gene=gene,
             Bin=1:20,RelativePseudotime=((1:20)-.5)/20,Mean=NA_real_,Cells=0))
    do.call(rbind,lapply(1:20,function(b){
      x<-d[[gene]][d$Bin==b];x<-x[is.finite(x)]
      data.frame(Scope=scope,Gene=gene,Bin=b,RelativePseudotime=(b-.5)/20,
                 Mean=if(length(x)>=5)mean(x) else NA_real_,Cells=length(x))
    }))
  }))
}
