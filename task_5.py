# password checker class

class PasswordChecker:
    def __init__(self, password):
        self.password = password

    def is_strong(self):
        if (len(self.password) >= 8 and
            any(char.isdigit() for char in self.password) and
            any(char.isupper() for char in self.password) and
            any(char.islower() for char in self.password)):
            return True
        return False
    
# exmaple usage
password1 = PasswordChecker("StrongPass1")
print("Is the password strong?", password1.is_strong())