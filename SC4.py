#Name: Cody
#Class: 6th Hour
#Assignment: SC4

#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all of the ratings.


Player1=int(input("Give me a number"))

Player2=int(input("Give me a number"))

Player3=int(input("Give me a number"))

Player4=int(input("Give me a number"))

Judge = Player1 + Player2 + Player3 + Player4

print(Judge/4)

