class Bivariate():
     
    def quanqual(dataset):
        
        quan=[]
        qual=[]
        
        for col in dataset.columns:
            if(dataset[col].dtypes == "O"):
                qual.append(col)
            else:
                quan.append(col)
                
        return quan,qual