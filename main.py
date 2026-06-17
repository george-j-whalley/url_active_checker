import requests

# Default Check Websites
urls = {
    "ORIGINATE > DEV3":"https://dev.samepagesoftware.com/router/login/loginPrivate.jsp",
    "ORIGINATE > NEW > QA":"https://qa.aryzasoftware.com/router/login/loginPrivate.jsp?language=en",
    "ORIGINATE > EBP > QA":"https://qaloans.ebpmoney.com.au/router/login/loginPrivate.jsp?language=en",
    "ORIGINATE > EBP > PROD":"https://loans.ebpmoney.com.au/router/login/loginPrivate.jsp?language=en",
    "ORIGINATE > AZORA > QA":"https://qalending.azora.com.au/router/login/loginPrivate.jsp?language=en",
    "ORIGINATE > AZORA > PROD":"https://lending.azora.com.au/router/login/loginPrivate.jsp?language=en",
    "DECIDE > SHARED > QA":"https://app-aryza-lending-decide-ui-qa-us-001.azurewebsites.net",
    "DECIDE > SHARED > UAT":"https://app-aryza-lending-decide-ui-uat-ae-002.azurewebsites.net",
    "DECIDE > SHARED > PROD":"https://app-aryza-lending-decide-ui-prod-ae-001.azurewebsites.net",
    "WEB PORTAL > EBP > QA":"https://portal-uat-george.anchor.co.uk/ebpApplicationForm",
    "WEB PORTAL > EBP > UAT":"https://portal-uat-apply.ebpmoney.com.au/ebpApplicationForm",
    "WEB PORTAL > EBP > PROD":"https://apply.ebpmoney.com.au/ebpApplicationForm",
    "WEB PORTAL > AZORA > QA":"https://portal-uat-azora.anchor.co.uk/Home",
    "WEB PORTAL > AZORA > UAT":"https://portal-uat-apply.azora.com.au/Home",
    "WEB PORTAL > AZORA > PROD":"https://apply.azora.com.au/Home",
}

# Capture Requested Opperation
def user_request():
    print("-----------------------------------------------------")
    print("1. Run Default Checks 🔄️")
    print("2. Check spesfic URL 👁️")
    print("3. Exit ❌")
    print("-----------------------------------------------------")
    user_input = input("> ")
    handle_user_input(user_input)

# Handle Input 
def handle_user_input(requested_opperation):
    # Handle request
    if requested_opperation == "1":
        check_default_urls(urls)
    elif requested_opperation == "2":
        check_spesfic_url()
    else:
        exit()

# Check URL Function
def request_url(url, name):
    try: 
        response = requests.get(url, timeout = 5, allow_redirects=True)
        status = response.status_code
        if status == 200:
            print(f"🖥️  {name}: 🟢 ONLINE ({status})")
        elif status in [301, 302, 307, 308]:
            print(f"🖥️  {name}: 🔵 REDIRECTING ({status})")
        elif status == 401:
            print(f"🖥️  {name}: 🟡 LOGIN REQUIRED 🔐 ({status})")
        elif status == 403:
            print(f"🖥️  {name}: 🟡 LOCKED / FORBIDDEN 🔐 ({status})")
        elif status == 404:
            print(f"🖥️  {name}: 🟠 NOT FOUND ({status})")
        elif 400 <= status < 500:
            print(f"🖥️  {name}: 🟠 CLIENT ERROR ({status})")
        elif 500 <= status < 600:
            print(f"🖥️  {name}: 🔴 SERVER ERROR ({status})")
        else:
            print(f"🖥️  {name}: ⚪ UNKNOWN STATUS ({status})")
    except requests.exceptions.Timeout:
        print(f"🖥️  {name}: 🔴 TIMEOUT")
    except requests.exceptions.ConnectionError:
        print(f"🖥️  {name}: 🔴 CONNECTION ERROR")
    except requests.exceptions.SSLError:
        print(f"🖥️  {name}: 🔴 SSL ERROR")
    except requests.exceptions.RequestException as e:
        print(f"🖥️  {name}: 🔴 OFFLINE ({e})")

# Check default urls
def check_default_urls(urls):
    # Loop through urls object
    for name, url in urls.items():
        request_url(url, name)
    # Callback
    user_request()

# Check spesfic url
def check_spesfic_url():
    # Capture the URL to check
    print("Enter the URL to ping: ")
    url = input(">> ")
    # Try to call it
    request_url(url, url)
    # Callback
    user_request()

# Run user input function
user_request()