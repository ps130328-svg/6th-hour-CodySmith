#Name: Cody
#Class: 6th Hour
#Assignment: HW13


#1. Import the random function
import random
#2. Create a variable called 'temp' that randomly generates a number between 1 and 30
temp = random.randint(1,30)
print(temp)
#3. Go to the link below and convert the flowchart into pseudocode in comments, then code the flowchart completely:
#https://adacomputerscience.org/images/content/computer_science/design_and_development/program_design/figures/ada_cs_design_flow_ifelseif.svg

#if temp is 20 or higher print its hot
if temp > 20:
    temp =random.randint(1,30)
    print(temp)
print ("Temp is hot")
#if temp higher than 10 print its mild
print ("Temp is mild")
elif temp > 10:
    (temp) =random.randint(1,30)
    print(temp)
#if temp under 10 print its cold
print ("Temp is cold")
#print thank you
print ("Thank you")