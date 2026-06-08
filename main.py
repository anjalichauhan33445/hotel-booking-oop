import pandas as pd

df = pd.read_csv("hotels.csv", dtype={"id": str})
df_cards =pd.read_csv("cards.csv", dtype=str).to_dict(orient='records')

class Hotel:
    def __init__(self,hotel_id):
        self.hotel_id = hotel_id
        self.name = df.loc[df["id"] == self.hotel_id, "name"].squeeze() 

    def book(self):
        """ Change the availability to yes """
        df.loc[df["id"] == self.hotel_id, "available"] = "no"
        df.to_csv("hotels.csv",index=False)
        

    def available(self):
        """ Returns True if the hotel is available """
        availability = df.loc[df["id"] == self.hotel_id, "available"].squeeze()

        if availability=="yes":
            return True
        else:
            return False
        

class CreditCard:
    def __init__(self, card_number):
        self.card_no = card_number

    def validate(self, expiration, cvc, holder):
        holder = holder.upper()
        card_data = {'number': self.card_no, 'expiration': expiration,'cvc': cvc, 'holder': holder}

        if card_data in df_cards:
            return True
        else:
            return False



class ReservationTicket:
    def __init__(self, cust_name, hotel_object):
        self.cust_name = cust_name
        self.hotel = hotel_object
        
    def generate(self):
        content = f"""
            Thank you for your reservation!
            Here is your reservation data:
            Customer name : {self.cust_name}
            Hotel name : {hotel.name}

                """
        return content

print(df)    
hotel_ID = input("Enter the hotel id: ")
hotel = Hotel(hotel_ID)

if hotel.available():
    credit_card = CreditCard(card_number = '5678')
    if credit_card.validate(expiration = '12/28',cvc = '456', holder = "Shelly Arora"):
        hotel.book()
        name = input("Enter your name: ")
        reservation_ticket = ReservationTicket(name, hotel)
        print(reservation_ticket.generate())
    else:
        print("There was a problem with your payment! ")    
else:
    print("The hotel you entered isn't free")    
