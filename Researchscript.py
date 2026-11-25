import ephem
import math

#Any variable with "T" infront of them means Topocentric

def Yallop_qtest(ARCV, W', date): 
    Person = ephem.Observer()
    # strings for longitude and latitude so that they get read as degrees
    Person.lat = ""
    Person.lon = ""
    Person.elevation = 
    Person.

    sun = ephem.Sun()
    moon = ephem.Moon()

    ARCL = abs(moon.elong()) #To prevent the value coming out negative

    D_sun = sun.compute(Observer)
    D_Moon = moon.compute(Observer)

    EarthRadius = 6378.137 #radius is in km
    Dist_Moon = moon.earth_distance * (ephem.meters_per_au/1000) #dividing by 1000 to convert to km

    pie = math.asin(EarthRadius/Dist_Moon)

    Semi_Diameter = 0.27245*pie # This gives the apparent geocentric size of the moon, 0.27245 is the RadiusMoon/RadiusEarth
    TSemi_Diamter = Semi_Diameter*(1+(math.sin(h)*math.sin(pie))) # This adjusts the apparents size of moon from the surface as we are closer to the moons
    w_p = TSemi_Diamter(1-math.cos(ARCL))

    f(w_p) = 11.8371 - 6.3226 * w_p + 0.7319 * (w_p ** 2) - 0.1018 * (w_p ** 3) #This provides the minimum ARCV threshold for given topocentric crescent width.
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