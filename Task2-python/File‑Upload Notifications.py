class FileUpload :
    def __init__(self):
        self.users = []

    def add_user(self,user_name):
        self.users.append(user_name)

    def remove_user(self,user_name):
        self.users.remove(user_name)

    def upload_file(self, user, file_name):
        print(f"{user} aploaded {file_name}")
        self.notify_users(user,file_name)

    def notify_users(self,user_name,file_name):                                                   
        for user in self.users:
            user.update(user_name, file_name)

class SendEmail:

    def update(self ,user, file_name):
        self.update_email(user,file_name)

    def update_email(self,user,file_name):
        print(f"The email send to {user} that {file_name} has uploaded")

        
class LoggerUpload:
    def update(self ,user, file_name):
        self.update_looger(user,file_name)

    def update_looger(self,user,file_name):
        print(f"[LOG] {user} uploaded {file_name}")

class UpdateDashboard:
    def update(self ,user, file_name):
        self.update_dashboard(user,file_name)

    def update_dashboard(self,user,file_name):
        print(f"Dashboard updated for {user}")

def main():

   uploader = FileUpload()

   uploader.add_user(SendEmail())
   uploader.add_user(LoggerUpload())
   uploader.add_user(UpdateDashboard())

   uploader.upload_file("alice", "report.pdf")

main()

class SendEmail:
    def update(self, user, file_name):
        self.ubdate_email(user, file_name)

    def ubdate_email(self, user, file_name):
        print(f"The email send to {user} that {file_name} has uploaded")

class LoggerUpload:
    def update(self, user, file_name):
        self.ubdate_looger(user, file_name)

    def ubdate_looger(self, user, file_name):
        print(f"[LOG] {user} uploaded {file_name}")

class UpdateDashboard:
    def update(self, user, file_name):
        self.update_dashboard(user, file_name)

    def update_dashboard(self, user, file_name):
        print(f"Dashboard updated for {user}")

def main():
    uploader = FileUpload()

    uploader.add_user(SendEmail())
    uploader.add_user(LoggerUpload())
    uploader.add_user(UpdateDashboard())

    uploader.upload_file("alice", "report.pdf")

main()

"""i use  OBSERVER PATTERN  because it  enable adding/removing a subscriber with zero changes to upload file
logic allow multiple subscribers per event and 
that logic of  observer Pattern that make events(observers) are automaticly notified""" 
     