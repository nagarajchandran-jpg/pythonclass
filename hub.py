from selenium.webdriver import Chrome
from time import sleep
driver=Chrome()
driver.maximize_window()


driver.get("https://demowebshop.tricentis.com/")
sleep(4)


class Test_RegisterPage:
   def test_register_link(self):
       driver.find_element("xpath","//a[.='Register']").click()
       sleep(2)


   def test_clickgender(self):
       driver.find_element("id","gender-female").click()


   def test_fname(self):
       driver.find_element("id","FirstName").send_keys("Nagaraj")


   def test_lname(self):
       driver.find_element("id","LastName").send_keys("chandran")


   def test_email(self):
       driver.find_element("id","Email").send_keys("nagarajjj@gmail.com")


   def test_password(self):
       driver.find_element("id","Password").send_keys("123456")


   def test_confirmpass(self):
       driver.find_element("id","ConfirmPassword").send_keys("123456")


   def test_reg_button(self):
       driver.find_element("id","register-button").click()
       sleep(3)


   def test_continuee(self):
       driver.find_element("xpath","//input[@value='Continue']")
       sleep(3)


   def test_logout(self):
       driver.find_element("xpath","//a[.='Log out']").click()
       sleep(3)






class TestLogin:
   def test_clicklog(self):
       driver.find_element("xpath","//a[.='Log in']").click()


   def test_logemail(self):    driver.find_element("id","Email").send_keys("nagarajjj@gmail.com")


   def test_logpass(self):
       driver.find_element("id","Password").send_keys("123456")
       sleep(11)





