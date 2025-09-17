class Report:
     def __init__(self, title, has_toc, has_data, has_chart, has_appendix): 
        self.title = title 
        self.has_toc = has_toc 
        self.has_data = has_data 
        self.has_chart = has_chart 
        self.has_appendix = has_appendix

     def __str__(self):
       return(f"Report title:{self.title} ,Report toc:{self.has_toc} ,Report data:{self.has_data} ,Report chart :{self.has_chart} ,Report appendix :{self.has_appendix} ")

     
class ReportBuilder:
    def __init__(self):
        self.report_title = None
        self.report_has_toc = False
        self.report_has_data = False
        self.report_has_chart = False
        self.report_has_appendix = False

    def title(self,title):
        self.report_title = title
        return self
    
    def toc(self,toc):
        self.report_has_toc = toc
        return self
    
    def data(self,data):
        self.report_has_data = data
        return self
    
    def chart(self,chart):
        self.report_has_chart = chart
        return self
    
    def appendix(self,appendix):
        self.report_has_appendix = appendix
        return self
    
    def build(self):
        return Report(self.report_title,self.report_has_toc,
                      self.report_has_data,self.report_has_chart
                      ,self.report_has_appendix)
    
bulder = ReportBuilder()
report = bulder.title("Monthly Report").toc(True).data(True).chart(False).appendix(False).build()


print(report)
  
"""i use BULIDER PATTERN because it solution the problem of creating complicated objects step by step
by using a builder class that provides methodes for setting each attribute of the objects"""