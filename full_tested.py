# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait
# import openpyxl
# import pytest
# class sauce:
#     def __init__(self,cus):
#         self.cus=cus
#         self.driver=webdriver.Chrome()
#         self.driver.maximize_window()
#         self.wait=WebDriverWait(self.driver,10)


#     def open_brow(self,url):
#         self.driver.get(url)
        
    
#     def login(self, username, password):

#         self.driver.find_element(By.ID, "user-name").send_keys(username)
#         self.driver.find_element(By.ID, "password").send_keys(password)
#         self.driver.find_element(By.ID, "login-button").click()
#         self.wait.until(EC.url_contains("inventory.html"))
#         assert "inventory.html" in self.driver.current_url
#         print("Login successful")
#         self.prdts_choose()
    
#     def prdts_choose(self):
#         time.sleep(3)
#         self.driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-backpack"]').click()
#         cart=self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
#         assert cart.text=="1"
#         print("1 items successfully added")
#         time.sleep(1)
#         self.driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-bike-light"]').click()
#         cart=self.driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
#         assert cart.text=="2"
#         print("2 items successfully added")
#         time.sleep(1)
        
#         self.driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-bolt-t-shirt"]').click()
#         cart=self.driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
#         assert cart.text == "3"
#         print("3 items successfully added")
#         time.sleep(1)
#         self.carts()

#     def carts(self):
#         self.driver.find_element(By.XPATH,'//*[@id="shopping_cart_container"]/a').click()
#         assert "cart.html" in self.driver.current_url
#         print("Cart page opened")
#         time.sleep(1)
#         self.driver.find_element(By.XPATH,'//*[@id="remove-sauce-labs-backpack"]').click()
#         cart=self.driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
#         assert cart.text=="2"
#         print("Item removed successfully")
#         time.sleep(1)
#         self.driver.find_element(By.XPATH,'//*[@id="checkout"]').click()
#         time.sleep(1)
#         self.checkout()

#     def checkout(self):
#         time.sleep(1)
#         assert "checkout-step-one.html" in self.driver.current_url
#         print("Check-out first page opened")
#         for i in self.cus:
#             self.driver.find_element(By.XPATH,'//*[@id="first-name"]').send_keys(i[0])
#             time.sleep(1)
#             fn=self.driver.find_element(By.XPATH,'//*[@id="first-name"]')
#             assert fn.text!=" "
#             print("First name given")
#             self.driver.find_element(By.XPATH,'//*[@id="last-name"]').send_keys(i[1])
#             fn=self.driver.find_element(By.XPATH,'//*[@id="last-name"]')
#             assert fn.text!=" "
#             print("Second name given")
#             time.sleep(1)
#             self.driver.find_element(By.XPATH,'//*[@id="postal-code"]').send_keys(i[2])
#             fn=self.driver.find_element(By.XPATH,'//*[@id="postal-code"]')
#             # assert fn.text.isdigit()
#             print("Pincode is given")
#             time.sleep(1)
#             self.driver.find_element(By.XPATH,'//*[@id="continue"]').click()
#             time.sleep(2)
#             break
#         self.overview()

#     def overview(self):
#         assert "checkout-step-two.html" in self.driver.current_url
#         print("Check-out second page opened")
#         time.sleep(6)
#         self.driver.find_element(By.XPATH,'//*[@id="finish"]').click()
#         time.sleep(3)
#         self.driver.find_element(By.XPATH,'//*[@id="back-to-products"]').click()
        
#         self.logout()

#     def logout(self):
#         time.sleep(3)
#         self.driver.find_element(By.XPATH,'//*[@id="react-burger-menu-btn"]').click()
#         time.sleep(3)
#         self.driver.find_element(By.XPATH,'//*[@id="logout_sidebar_link"]').click()
#         assert "https://www.saucedemo.com/" == self.driver.current_url
#         print("LOgged out successfully" )
#         time.sleep(2)
   


# wrkbk=openpyxl.load_workbook("data.xlsx")
# login=wrkbk["user_name"]
# login_data=[]
# for i in range(2,login.max_row+1):
#     usn=login.cell(i,1).value
#     pas=login.cell(i,2).value
#     login_data.append((usn,pas))
               
# cussheet=wrkbk["customers"]
# cus=[]
# for i in range(2,cussheet.max_row+1):
#     fname=cussheet.cell(i,1).value
#     lname=cussheet.cell(i,2).value
#     pcode=cussheet.cell(i,3).value
#     cus.append((fname,lname,pcode))
    
# @pytest.mark.parametrize("username,password", login_data)

# def test_login(username, password):

#     obj = sauce(cus)

#     try:
#         obj.open_brow("https://www.saucedemo.com/")
#         obj.login(username, password)
#     finally:
#         obj.driver.quit()













# # driver = webdriver.Chrome()
# # driver.get("https://www.saucedemo.com/")
# # # driver.maximize_window()
# # time.sleep(2)
# # wait = WebDriverWait(driver, 10)

# # driver.find_element(By.XPATH,"//*[@id='user-name']").send_keys("problem_user")
# # driver.find_element(By.XPATH,"/html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input").send_keys("secret_sauce")
# # driver.find_element(By.ID, "login-button").click()
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-backpack"]').click()
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="shopping_cart_container"]/a').click()
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="checkout"]').click()
# # time.sleep(3)
# # wait.until(EC.visibility_of_element_located(
# #     (By.ID, "first-name"))).send_keys("Barath")
# # time.sleep(2)
# # driver.find_element(By.ID,"last-name").send_keys("p")
# # # driver.find_element(By.XPATH,'//*[@id="first-name"]').send_keys("BArath")
# # # time.sleep(3)
# # # driver.find_element(By.XPATH,'//*[@id="last-name"]').send_keys("waj")
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="postal-code"]').send_keys(612345)
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="continue"]').click()
# # time.sleep(3)
# # driver.find_element(By.ID,"finish").click()
# # time.sleep(3)
# # print(driver.title)
# # driver.close()








import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import openpyxl
import pytest


class sauce:

    def __init__(self):
    
        self.driver=webdriver.Chrome()
        self.driver.maximize_window()
        self.wait=WebDriverWait(self.driver,10)


    def open_brow(self,url):
        self.driver.get(url)
       
    
    def login(self, username, password):
        time.sleep(1)
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        time.sleep(1)
        self.driver.find_element(By.ID, "password").send_keys(password)
        time.sleep(1)
        self.driver.find_element(By.ID, "login-button").click()

        assert "inventory.html" in self.driver.current_url
        print("Login successful")
        
    
    def prdts_choose(self):
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-backpack"]').click()
        cart=self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        assert cart.text=="1"

        print("1 items successfully added")
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-bike-light"]').click()
        cart=self.driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
        assert cart.text=="2"
        print("2 items successfully added")
        
        time.sleep(1)
        self.carts()

    def carts(self):
        self.driver.find_element(By.XPATH,'//*[@id="shopping_cart_container"]/a').click()
        assert "cart.html" in self.driver.current_url
        print("Cart page opened")
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="remove-sauce-labs-backpack"]').click()
        cart=self.driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
        assert cart.text=="1"
        print("Item removed successfully")
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="checkout"]').click()
        time.sleep(1)
        # self.checkout()

    def checkout(self,fname,lname,pincode):
        time.sleep(1)
        assert "checkout-step-one.html" in self.driver.current_url
        print("Check-out first page opened")
        self.driver.find_element(By.XPATH,'//*[@id="first-name"]').send_keys(fname)
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="last-name"]').send_keys(lname)
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="postal-code"]').send_keys(pincode)
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="continue"]').click()
        
        assert "checkout-step-two.html" in self.driver.current_url
        print("Successfully entered")
        

    def overview(self):
        assert "checkout-step-two.html" in self.driver.current_url
        print("Check-out second page opened")
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="finish"]').click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="back-to-products"]').click()
        
        self.logout()

    def logout(self):
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="react-burger-menu-btn"]').click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@id="logout_sidebar_link"]').click()
        assert "https://www.saucedemo.com/" == self.driver.current_url
        print("LOgged out successfully" )
        time.sleep(1)
   


wrkbk=openpyxl.load_workbook("data.xlsx")
login=wrkbk["user_name"]
login_data=[]
for i in range(2,login.max_row+1):
    usn=login.cell(i,1).value
    pas=login.cell(i,2).value
    login_data.append((usn,pas))
               
cussheet=wrkbk["customers"]
cus=[]
for i in range(2,cussheet.max_row+1):
    fname=cussheet.cell(i,1).value
    lname=cussheet.cell(i,2).value
    pcode=cussheet.cell(i,3).value
    cus.append((fname,lname,pcode))
    
@pytest.mark.parametrize("username,password" 
                        , login_data
                        )

def test_login(username, password):
    obj=sauce()
    try:
        obj.open_brow("https://www.saucedemo.com/")
        obj.login(username, password)
    finally:
        obj.driver.quit()

@pytest.mark.parametrize("fname,lname,pincode",
                        cus
                        )

def test_cus(fname,lname,pincode):
    obj=sauce()
    try:
        obj.open_brow("https://www.saucedemo.com/")
        obj.login("standard_user","secret_sauce")
        obj.prdts_choose()
        obj.checkout(fname,lname,pincode)
    finally:
        obj.driver.quit()
    














# driver = webdriver.Chrome()
# driver.get("https://www.saucedemo.com/")
# # driver.maximize_window()
# time.sleep(2)
# wait = WebDriverWait(driver, 10)

# driver.find_element(By.XPATH,"//*[@id='user-name']").send_keys("problem_user")
# driver.find_element(By.XPATH,"/html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input").send_keys("secret_sauce")
# driver.find_element(By.ID, "login-button").click()
# time.sleep(3)
# driver.find_element(By.XPATH,'//*[@id="add-to-cart-sauce-labs-backpack"]').click()
# time.sleep(3)
# driver.find_element(By.XPATH,'//*[@id="shopping_cart_container"]/a').click()
# time.sleep(3)
# driver.find_element(By.XPATH,'//*[@id="checkout"]').click()
# time.sleep(3)
# wait.until(EC.visibility_of_element_located(
#     (By.ID, "first-name"))).send_keys("Barath")
# time.sleep(2)
# driver.find_element(By.ID,"last-name").send_keys("p")
# # driver.find_element(By.XPATH,'//*[@id="first-name"]').send_keys("BArath")
# # time.sleep(3)
# # driver.find_element(By.XPATH,'//*[@id="last-name"]').send_keys("waj")
# time.sleep(3)
# driver.find_element(By.XPATH,'//*[@id="postal-code"]').send_keys(612345)
# time.sleep(3)
# driver.find_element(By.XPATH,'//*[@id="continue"]').click()
# time.sleep(3)
# driver.find_element(By.ID,"finish").click()
# time.sleep(3)
# print(driver.title)
# driver.close()
