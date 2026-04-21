#Weather report
#import all needed sources request do request for API; Qt is for alignment
import sys
import  requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, 
                            QLineEdit, QVBoxLayout)
from PyQt5.QtCore import Qt

#making app
class WeatherApp(QWidget):
    def __init__ (self):
        super().__init__()
        self.city_label=QLabel("Enter City Name: ", self)
        self.city_input=QLineEdit(self)
        self.get_weather_button=QPushButton("Get Weather", self)   #here we request API
        self.temperature_label=QLabel(" ", self)
        self.emoji_label=QLabel("☀️", self)
        self.description_label=QLabel("    ", self)
        self.initUI()
    
    #define UI/ how app will look like
    def initUI(self):
        self.setWindowTitle("Weahter App")

        vbox=QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)   #we do not laign get weather not needed
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
#CSS style
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
                        QLabel{
                           font=familu: calibri;
                           }
                           QLabel#city_label{
                           font-size: 40px;
                           font-style: italic;
                           }
                           QLineEddit#city_input{
                           font-size: 40px;
                           }
                           QPushButton#get_weather_button{
                           font-size: 30px;
                           font-weight: bold;
                           }
                           Qlabel#temperature_label{
                           font-size: 75px;
                           }
                           QLabel#emoji_label{
                           font-size: 100px;
                           font-family: Segoe UI emoji;
                           }
                           QLabel#description_label{
                           font-size: 50px;
                           }
""")
        #giving property to a button
        self.get_weather_button.clicked.connect(self.get_weather)

#connecting app with openweather site API 
    def get_weather(self):
        api_key="13665c28a8637413abde7095e667ae0b"
        city=self.city_input.text()     #makign readable city name 
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response=requests.get(url) 
            response.raise_for_status()   #manualy raise exeptions that are normalu HTTPErrors as by default are nor managed
            data = response.json()    #this has to be converted to json format
#cod has to be 200  when cod is read
            if data ["cod"]==200:
                self.display_weather(data)

        except requests.exceptions.HTTPError:     #HTPError is in requests imported at start has to be callled
             match+response.status_code:
                 case 400:
                     self.display_error("Bad request \nPlease check your input")
                 case 401:
                     self.display_error("Unautorized \nInvalid API key")
                 case 403:
                     self.display_error("Forbiden \nAccess id denied")
                 case 404:
                     self.display_error("Not Found \nCity not found")
                 case 500:
                     self.display_error("Internal Server error \nPlease try again later")
                 case 502:
                     self.display_error("Invalid gateway \nInvalid response from the server")
                 case 503:
                     self.display_error("Service Unavailable \nServer is down")
                 case 504:
                     self.display_error("Gateway Timeout \nNo response from the server")
                 case _:
                     self.display_error("HTTP error occured \n {http_error}")
        #exceptions in case of wrong UI; link errors, ect...
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error \ncheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error: \nThe reques timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects \nCheck your URL!")
        except requests.exceptions.RequestException as http_error:
            self.display_error(f"Request Error: \n {http_error}")  #hav eto deifne http_error as explanation object 
    

#making exceptions whan cod is not 200
    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

#showing resault readable
    def display_weather(self, data):
        #print(data)  this prints entie data from website, and required is only temp from main
        self.temperature_label.setStyleSheet("font-size: 35px;")
        #temperature calculation
        temperature_K=data["main"]["temp"]
        temperature_C =temperature_K-273.15
        temperature_F =temperature_K*9/5-459.67
        #weather id for weather description+emoji
        weather_id=data["weather"][0]["id"]
        #now we are looking adn taking description from (data)
        weather_description=data["weather"][0]["description"]
        #print temperature on display
        self.temperature_label.setText(f"{temperature_C:.0f}℃")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)

#adding emoji as decoration   taken from data as well  3 digit  No.
    @staticmethod
    def get_weather_emoji(weather_id):
        if  200 <=weather_id <=232:
            return "🌩️"
        elif 300<=weather_id<=321:
            return "🌦️"
        elif 500<=weather_id<=531:
            return "🌧️"
        elif 600<=weather_id <=622:
            return "🌨️"
        elif 700<=weather_id<=741:
            return "🌫️"
        elif weather_id==762:
            return "🌋"
        elif weather_id==771:
            return "💨"
        elif weather_id==781:
            return "🌪️"
        elif weather_id==800:
            return "☀️"
        elif 801<=weather_id<=804:
            return "⛅"
        else:
            return " "

#run file directly, open window and close 
if __name__=='__main__':
    app=QApplication(sys.argv)
    weather_app=WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
