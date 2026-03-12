import time
import random
import string
class URLShortener:
    def __init__(self):
        self.url_map = {}     
        self.expiry = {}      
        self.clicks = {}       
        self.requests = []    

    def generate_code(self, length=6):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    def rate_limit(self):
        now = time.time()

        self.requests = [t for t in self.requests if now - t < 10]

        if len(self.requests) >= 5:
            return False

        self.requests.append(now)
        return True
    def shorten(self, long_url, expiry_seconds):

        if not self.rate_limit():
            print("Rate limit exceeded. Try later.")
            return

        code = self.generate_code()

        self.url_map[code] = long_url
        self.expiry[code] = time.time() + expiry_seconds
        self.clicks[code] = 0

        print("Short URL: short.ly/" + code)
    def redirect(self, code):

        if code not in self.url_map:
            print("URL not found")
            return

        if time.time() > self.expiry[code]:
            print("Link expired")
            return

        self.clicks[code] += 1

        print("Redirecting to:", self.url_map[code])

    def analytics(self, code):

        if code not in self.url_map:
            print("URL not found")
            return

        print("Original URL:", self.url_map[code])
        print("Total Clicks:", self.clicks[code])
        print("Expiry Time:", time.ctime(self.expiry[code]))

shortener = URLShortener()

while True:

    print("\n1. Shorten URL")
    print("2. Open Short URL")
    print("3. Analytics")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        long_url = input("Enter long URL: ")
        expiry = int(input("Enter expiry time (seconds): "))

        shortener.shorten(long_url, expiry)

    elif choice == "2":

        code = input("Enter short code: ")
        shortener.redirect(code)

    elif choice == "3":

        code = input("Enter short code: ")
        shortener.analytics(code)

    elif choice == "4":
        print("Exiting program")
        break

    else:
        print("Invalid choice")