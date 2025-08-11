import subprocess
import json
from time import sleep
import pandas as pd

def latitude(n):
    return df['latitude'].values[n]
    
def longitude(n):
    return df['longitude'].values[n]

def ambil_kecamatan(latitude, longitude):
    url = 'https://nominatim.openstreetmap.org/reverse?lat={}&lon={}&format=json'.format(latitude, longitude)
    while True:
        try:
            response = subprocess.check_output(["curl", url]) #curl, output in bytes
            response = response.decode('utf-8') #bytes to str
            response = json.loads(response) #str to json
            
            #Kecamatan in OSM is called "city_district" or "municipality"
            if "city_district" in response["address"]:
                return response["address"]["city_district"]
            if "municipality" in response["address"]:
                return response["address"]["municipality"]
        except Exception as e:
            print(e)
            sleep(10)
    
def main():
    global df
    df = pd.read_csv('places.csv')
    kecamatan = []
    #kecamatan = ['Wonokromo', 'Mulyorejo', 'Sukolilo', 'Mulyorejo', 'Sukolilo', 'Wonokromo', 'Gubeng', 'Wonokromo', 'Tegalsari', 'Tenggilis Mejoyo', 'Tenggilis Mejoyo', 'Gubeng', 'Sukolilo', 'Sukolilo', 'Gubeng', 'Simokerto', 'Genteng', 'Genteng', 'Gubeng', 'Tegalsari', 'Sawahan', 'Tambaksari', 'Wonokromo', 'Sawahan', 'Sawahan', 'Bubutan', 'Bubutan', 'Sukomanunggal', 'Dukuh Pakis', 'Krembangan', 'Mulyorejo', 'Gayungan', 'Wonocolo', 'Rungkut', 'Bubutan', 'Bubutan', 'Lakarsantri', 'Lakarsantri', 'Wiyung', 'Tandes', 'Tandes', 'Asemrowo', 'Asemrowo', 'Benowo', 'Pakal', 'Lakarsantri', 'Tandes', 'Sukomanunggal', 'Sukomanunggal', 'Tandes', 'Sukomanunggal', 'Dukuh Pakis', 'Wiyung', 'Karang Pilang', 'Wiyung', 'Benowo', 'Asemrowo', 'Bulak', 'Simokerto', 'Krembangan', 'Mulyorejo', 'Pabean Cantian', 'Krembangan', 'Krembangan', 'Semampir', 'Pabean Cantian', 'Gunung Anyar', 'Tenggilis Mejoyo', 'Tenggilis Mejoyo', 'Rungkut', 'Gunung Anyar', 'Mulyorejo', 'Sawahan', 'Tambaksari', 'Tambaksari', 'Gubeng', 'Gubeng', 'Wonocolo', 'Krembangan', 'Krembangan', 'Krembangan']
    
    for n, row in df.iterrows():
        #print(n)
        #print(latitude(n))
        #print(longitude(n))
        kecamatan.append(ambil_kecamatan(latitude(n), longitude(n)))
        #print(kecamatan)
        sleep(5)
        
    df['kecamatan'] = kecamatan
    df.to_csv("places - updated.csv", index = False)
    
if __name__ == "__main__":
    main()