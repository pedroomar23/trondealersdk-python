from json import JSONDecoder, JSONEncoder
import requests
from audioop import error
from data.register import RegisterReq
from data.register import RegisterResp

# Register 
def register(name: str, webhook_url: str, webhook_secret: str, payout_method: str, sweep_wallet_evm: str, sweep_wallet_tron: str):
    registerResq = RegisterReq(
        name= name, 
        webhook_url= webhook_url, 
        webhook_secret= webhook_secret, 
        payout_method= payout_method, 
        sweep_wallet_evm= sweep_wallet_evm, 
        sweep_wallet_tron= sweep_wallet_tron
    )
    print(registerResq)
    jsonBody = JSONEncoder().encode(registerResq.__fromJson__)

    try: 
        response = requests.get(
            "https://trondealer.com/api/v2/clients/register-open",
            json= jsonBody,
            headers= {
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
        )

        if response.status_code == 201:
            registerResp = JSONDecoder(RegisterResp.__fromJson__)
            print("✅ DEBUG: JSON RESPONSE", registerResp)
        elif response.status_code == 400:
            print("❌ DEBUG: JSON RESPONSE FAILURE")
        elif response.status_code == 429:
            print("❌ DEBUG: JSON RESPONSE FAILURE")
        elif response.status_code == 500:
            print("❌ DEBUG: JSON RESPONSE FAILURE")
    except:
        print("❌ DEBUG: JSON FAILURE RESPONSE", error)



