import ephem
import math
import csv

#Any variable with "T" infront of them means Topocentric

def Yallop_qtest(longitude, latitude, date): 
    #Topocentric part
    Person = ephem.observer()
    Person.lon = "longitude"
    Person.lat = "latitude"
    Person.elevation = 0 #Yallop assumes sea level
    Person.pressure = 0 #Yallop ignores refraction for ARCV

    sun = ephem.Sun(Person)
    moon = ephem.Moon(Person)

    ARCL = abs(moon.elong()) #To prevent the value coming out negative

    Dist_Moon = moon.earth_distance * (ephem.meters_per_au/1000) #dividing by 1000 to convert to km

    pie = math.asin(6378.137/Dist_Moon) #the number is Earth's radius in km. 

    Semi_Diameter = 0.27245*pie # This gives the apparent geocentric size of the moon, 0.27245 is the RadiusMoon/RadiusEarth
    TSemi_Diamter = Semi_Diameter*(1+(math.sin(h)*math.sin(pie))) # This adjusts the apparents size of moon from the surface as we are closer to the moons
    wp = TSemi_Diamter(1-math.cos(ARCL)) #Wp is topocentric width.

    f(wp) = 11.8371 - 6.3226 * w_p + 0.7319 * (w_p ** 2) - 0.1018 * (w_p ** 3) #This provides the minimum ARCV threshold for given topocentric crescent width.
    q-test = (ARCV - f(w_p))/10
        if q-test>+0.216:
            print("(A) easily visible to the unaided eye")
        elif 0.216>q-test>-0.014:
            print("(B) visible under perfect atmospheric conditions")
        elif -0.014>q-test>-0.160:
            print("(C) may need optical aid to find the thin crescent moon before it can be seen With the unaided eye")
        elif -0.160>q-test>-0.232:
            print("(D) can only be seen With binoculars or telescope")
        elif -0.232>q-test>-0.293:
            print("(E) below the normal limit  For detection With a telescope")
        elif q-test<-0.293:
            print("(F) Not visible below the Danjon limit")