import sys,requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather Application")

        self.cityName = QLineEdit(self)
        self.btnSearch = QPushButton("🔎", self)

        self.temp_label = QLabel(self)
        self.temp_emoji_label = QLabel(self)
        self.temp_desc_label = QLabel(self)

        self.initUI()

    def initUI(self):
        self.cityName.setPlaceholderText("Enter a city")

        self.temp_label.setObjectName("temp")
        self.temp_emoji_label.setObjectName("emoji")

        self.setStyleSheet("""
                                QLineEdit{
                                    font-size: 20px;
                                    padding: 10px;
                                    width: 250px;
                                    border: 2px solid;
                                    border-radius: 10px;
                                    margin: 5px;
                                }
                                QPushButton{
                                    font-size: 20px;
                                    padding: 10px;
                                    border: 2px solid;
                                    border-radius: 22px;
                                    margin: 5px;
                                    background-color: hsl(217, 100%, 60%);
                                }
                                QPushButton:hover{
                                    background-color: hsl(217, 100%, 40%);
                                }
                                QLabel{
                                    font-size: 25px;
                                }
                                QLabel#temp{
                                    font-size: 40px;
                                    font-weight: bold;
                                }
                                QLabel#emoji{
                                    font-size: 40px;
                                    font-family: Apple Color Emoji;
                                }
                            """)

        hbox = QHBoxLayout()

        hbox.addWidget(self.cityName)
        hbox.addWidget(self.btnSearch)

        vbox = QVBoxLayout()

        vbox.addLayout(hbox)
        vbox.addWidget(self.temp_label)
        self.temp_label.setAlignment(Qt.AlignCenter)
        vbox.addWidget(self.temp_emoji_label)
        self.temp_emoji_label.setAlignment(Qt.AlignCenter)
        vbox.addWidget(self.temp_desc_label)
        self.temp_desc_label.setAlignment(Qt.AlignCenter)

        self.setLayout(vbox)

        self.btnSearch.clicked.connect(self.getWeather)

    def getWeather(self):
        api_key = "blah"
        city = self.cityName.text()

        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
            response = requests.get(url)
            response.raise_for_status() #This statement will raise any exceptions that may occur. Normal Try block would not raise any HTTP Requests on its own.
            data = response.json()

            if data["cod"] == 200:
                self.displayWeather(data)

        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.dispayError("Bad Request")
                case 401:
                    self.dispayError("Unauthorized")                 
                case 402:
                    self.dispayError("Forbidden")              
                case 404:
                    self.dispayError("City Not Found")                   
                case 500:
                    self.dispayError("Internal server Error")                   
                case 502:
                    self.dispayError("Bad Gateway")                 
                case 503:
                    self.dispayError("Service Unavailable")                  
                case 504:
                    self.dispayError("Gateway Timeout")                  
                case _:
                    self.dispayError(f"HTTP Error: {requests.exceptions.HTTPError}")                   

        except requests.exceptions.ConnectionError:
            self.dispayError("Connection Error")         

        except requests.exceptions.Timeout:
            self.dispayError("Timeout Error")             

        except requests.exceptions.TooManyRedirects:
            self.dispayError("Too Many Redirects")            

        except requests.exceptions.RequestException as req_error:
            self.dispayError(f"Request Error: {req_error}")             

    def dispayError(self, message):
        self.temp_label.setText(message)
        self.temp_emoji_label.setText("")
        self.temp_desc_label.setText("")
    
    def displayWeather(self, data):
        self.temp_label.setText(f"{data["main"]["temp"]-273.15:.0f}°C/{(data["main"]["temp"]*9/5)-459.67:.0f}°F")
        self.temp_desc_label.setText(f"{data["weather"][0]["description"]}".capitalize())

        weather_id = data["weather"][0]["id"]
        self.temp_emoji_label.setText(self.getWeatherEmoji(weather_id))

    @staticmethod
    def getWeatherEmoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❆"
        elif weather_id == 800:
            return "☀️"
        else:
            return "☁️"


def main():
    app = QApplication(sys.argv)
    weatherApp = WeatherApp()
    weatherApp.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()