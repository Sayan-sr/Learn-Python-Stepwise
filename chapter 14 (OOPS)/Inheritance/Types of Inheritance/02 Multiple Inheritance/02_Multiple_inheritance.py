# Multiple Inheritance
# Multiple Inheritance is a type of inheritance where one child class inherits from more than one parent class. 


# Diagram
    #     Camera
    #        \
    #         \
    #          ▼
    #       Smartphone
    #          ▲
    #         /
    #        /
    #    MusicPlayer


# Here:

# Camera → Parent
# MusicPlayer → Parent
# Smartphone → Child

# The child inherits features from both parents.


class Camera:
    def take_photo(self):
        print("Photo taken")

class MusicPlayer:
    def play_music(self):
        print("Playing music")

class Smartphone(Camera, MusicPlayer):
    pass


s = Smartphone()

s.take_photo()
s.play_music()

# Output: 
# Photo taken
# Playing music