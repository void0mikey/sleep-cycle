# Sleep Cycle Project

import time
from datetime import datetime, timedelta


print("**********************************************************")
print("Welcome to Sleep Cycle! 🙏")
print("Tip :- Have a look at 'Info' before using the app! 😉")
print("**********************************************************")
print("")




print("-------------------------------------------------------------------------")
print("1. Start")
print("2. Info")
print("3. Quit")
opt = (input("Please enter (1/2/3) to continue: ")).strip()
print("-------------------------------------------------------------------------")


def start(opt) :
  while opt == "1" :
   print("")
   print("-------------------------------------------------------------------------")
 
   current_time = (input("Enter your current time in 12hr format (xx:xx) : ")).strip()
   current_time = current_time.replace("am", "")
   current_time = current_time.replace("pm", "")
   current_time = current_time.replace("AM", "")
   current_time = current_time.replace("PM", "")
   current_time = current_time.replace("Am", "")
   current_time = current_time.replace("Pm", "")
   current_time = current_time.replace("pM", "")
   current_time = current_time.replace("pM", "")
 
   suffix = input("AM or PM? : ").upper().strip()
 
   while suffix != "AM" and suffix != "PM" :
         print("INVALID INPUT")
         suffix = input("AM or PM? : ").upper().strip()

   try:
       now = datetime.strptime(current_time + " " + suffix, "%I:%M %p")
   except ValueError :
     print("Please enter current time in valid format ⚠️!")    
     continue

   time.sleep(1)
   print(f"Your current time is set to {current_time}{suffix} ✅")
   print("-------------------------------------------------------------------------")

   print("")

   print("-------------------------------------------------------------------------")
   print("3 Cycles (4.5 hours): The bare minimum survival amount. You will be tired")
   print("4 Cycles (6 hours): A solid, functional amount of sleep for busy nights")
   print("5 Cycles (7.5 hours): The ideal 'sweet spot' for most healthy adults")
   print("6 Cycles (9 hours): Excellent for full physical and mental recovery.")
   sleep_cycles = int(input("How many sleep cycles do you wish to sleep through? (3-6): "))
   print("")
 
   if sleep_cycles == 3 :
      target = now + timedelta(hours = 4, minutes = 30)

   elif sleep_cycles == 4 :
     target = now + timedelta(hours = 6)

   elif sleep_cycles == 5 :
     target = now + timedelta(hours = 7, minutes = 30)

   elif sleep_cycles == 6 :
     target = now + timedelta(hours = 9)

   else :
     print("invalid amt of cycles! Please retry")
     continue

   target_min = target
   target_max = target + timedelta(minutes = 30)

   print(f"{sleep_cycles} cycles huh? okay. ✅")
   print("-------------------------------------------------------------------------")

   print("Calculating...")
   time.sleep(2)
   print("")
 
   print("-------------------------------------------------------------------------")
   print(f'Your wake up time lies between {target_min.strftime("%I:%M %p")} and {target_max.strftime("%I:%M %p")} 👌')
   print("Have a good sleep; may your pillow be cold tonight!")
   print("-------------------------------------------------------------------------")
   time.sleep(1)

   print("-------------------------------------------------------------------------")
   print("1. Start")
   print("2. Info")
   print("3. Quit")
   opt = (input("Please enter (1/2/3) to continue: ")).strip()
   print("-------------------------------------------------------------------------")
   if opt == "1" : start("1")
   elif opt == "2" : info("2")
   elif opt == "3" : 
      print("Have good day/night!")
      break
   else :
    print(f"{opt} is not a valid option!")
    break


def info(opt) :
  while opt == "2" :
     print("-------------------------------------------------------------------------")
     print("👉 Have you 🫵  ever felt groggy and tired 🥴" ,"\n"
           "even when you woke up with good amount of sleep hours? 💤" , "\n"
           "well, let's understand the science behind it and hopefully, fix it today! ^_~")
     print("-------------------------------------------------------------------------")
 
     print("")
     print("Loading....")
     print("-------------------------------------------------------------------------")
     time.sleep(11)
    
     print("Every night, your brain repeats a series of sleep cycles. 🔄🧠")
     time.sleep(2)
     print("A single standard cycle lasts roughly 90 minutes and consists of two main categories: ⏳🕒")
     time.sleep(3)
     print("NON REM - (Stages 1 - 3): You drift from light sleep into deep, restorative slow-wave sleep. 💤✨")
     print("     Deep sleep is when your body repairs tissue, builds muscle, and strengthens your immune system. 💪🛡️")
     time.sleep(6)
     print("REM (Rapid Eye Movement): This is the final stage of the cycle where dreaming occurs. 🌌💭")
     print("Your brain processes emotions, consolidates memories, and clears out mental clutter 🧹🗂️")
     time.sleep(7)
 
     print("If your alarm goes off during deep sleep, your brain is caught off guard. 🚨💥")
     time.sleep(2)
     print("You will feel heavy, grumpy, and tired for hours. 🥱🧟")
     time.sleep(2)
     print("If your alarm goes off at the end of a REM cycle, ⏰🌅")
     time.sleep(2)
     print("you wake up naturally alert because your brain chemistry is already close to being awake. ⚡️🔋")
     print("-------------------------------------------------------------------------")
     print("")
     print("-------------------------------------------------------------------------")
     time.sleep(3)
     print("Hence, this app is built to give you an idea of your wake up time 🥱")
     print("based on your preffered sleep cycles tonight! 🔁")
     time.sleep(1)
     print("So, you can set your alarm based on it. 😉")
     print("Good Luck! 🌠")
     print("-------------------------------------------------------------------------")
     time.sleep(1)
  
     print("-------------------------------------------------------------------------")
     print("1. Start")
     print("2. Info")
     print("3. Quit")
     opt = (input("Please enter (1/2/3) to continue: ")).strip()
     print("-------------------------------------------------------------------------")
    
     if opt == "1" : start("1")
     if opt == "2" : info("2")
     if opt == "3" : 
       print("Have good day/night!")
       break
     else :
      print(f"{opt} is not a valid option!")
      break

def quit(opt) :
  print("Have a good day/night!")

 
if opt == "1" :
   start("1")

elif opt == "2" :
   info("2")

elif opt == "3" :
   quit("3")

else :
   print(f"{opt} is not a valid option!")

# jeez! i finished it finally lesgooooo 😊





