import argparse
from datetime import datetime
import ephem
import math



def parse_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as error:
        raise argparse.ArgumentTypeError("date must use YYYY-MM-DD format") from error
    return value

#Any variable with "T" infront of them means Topocentric

def Yallop_qtest(longitude, latitude, date): 
    #Topocentric part
    Person = ephem.Observer()
    Person.date = date.replace('-', '/') + ' 12:00'
    Person.lon = str(longitude)
    Person.lat = str(latitude)
    Person.elevation = 0 #Yallop assumes sea level

    sun = ephem.Sun(Person)
    moon = ephem.Moon(Person)

    SunsetTime = Person.next_setting(sun)
    Person.date = SunsetTime
    moon.compute(Person)
    if moon.alt < 0: # As moon sometimes sets before the sun between new moon and waxing crescent phase
        print("(F) Not visible below the Danjon limit")
        return None, None
    
    MoonsetTime = Person.next_setting(moon, start=SunsetTime)
    BestTime = ephem.Date(SunsetTime + (4/9) * (MoonsetTime - SunsetTime))
    Person.date = BestTime
    Person.pressure = 0
    sun.compute(Person)
    moon.compute(Person)
    ARCL = abs(moon.elong) #To prevent the value coming out negative

    Dist_Moon = moon.earth_distance * (ephem.meters_per_au/1000) #dividing by 1000 to convert to km

    pie = math.asin(6378.137/Dist_Moon) #the number is Earth's radius in km. 
    h = moon.alt + pie * math.cos(moon.alt)
    ARCV = math.degrees(h - sun.alt) #At best time sun's altitude is already negative, hence -- = + thus subtraction works, because ARCV is the difference between sun and Moon's altitude

    Semi_Diameter = 0.27245*pie # This gives the apparent geocentric size of the moon, 0.27245 is the RadiusMoon/RadiusEarth
    TSemi_Diamter = Semi_Diameter*(1+(math.sin(h)*math.sin(pie))) # This adjusts the apparents size of moon from the surface as we are closer to the moons
    wp = TSemi_Diamter*(1-math.cos(ARCL)) #Wp is topocentric width.
    wpp = math.degrees(wp)*60

    fwp = 11.8371 - 6.3226 * wpp + 0.7319 * (wpp ** 2) - 0.1018 * (wpp ** 3) #This provides the minimum ARCV threshold for given topocentric crescent width.
    qtest = (ARCV - fwp)/10
    if qtest>+0.216:
        print("(A) easily visible to the unaided eye")
    elif 0.216>qtest>-0.014:
        print("(B) visible under perfect atmospheric conditions")
    elif -0.014>qtest>-0.160:
        print("(C) may need optical aid to find the thin crescent moon before it can be seen With the unaided eye")
    elif -0.160>qtest>-0.232:
        print("(D) can only be seen With binoculars or telescope")
    elif -0.232>qtest>-0.293:
        print("(E) below the normal limit  For detection With a telescope")
    elif qtest<-0.293:
        print("(F) Not visible below the Danjon limit")

    return qtest, math.degrees(ARCL)


def main():
    parser = argparse.ArgumentParser(
        description="Calculate the Yallop q-test for a location and date."
    )
    parser.add_argument("longitude", type=float, help="longitude in decimal degrees")
    parser.add_argument("latitude", type=float, help="latitude in decimal degrees")
    parser.add_argument("date", type=parse_date, help="date in YYYY-MM-DD format")
    args = parser.parse_args()

    qtest, arcl = Yallop_qtest(args.longitude, args.latitude, args.date)
    if qtest is None:
        print("q-test value: N/A")
        print("ARCL: N/A")
    else:
        print(f"q-test value: {qtest:.3f}")
        print(f"ARCL: {arcl:.3f} degrees")


if __name__ == "__main__":
    main()
