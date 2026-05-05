from src.sf_web.starflex import StarFlex
import time

sf = StarFlex()
sf.open()
time.sleep(5)
login_page = sf.get_home_page()
login_page.login()
time.sleep(5)
sf.close()
print("Done")