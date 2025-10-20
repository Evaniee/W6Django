from selenium import webdriver

browser=webdriver.Firefox()
# Fetch a page - note use of django default port - so this is the home page
browser.get("http://localhost:8000")
# look for the word install on that page
assert browser.page_source.find('install')
