import pandas as pd

def ambil_wilayah(n):
    return [key for key, val in dict.items() if df['kecamatan'].values[n] in val][0]
    
def main():
    global dict
    dict = {'Surabaya Pusat' : ['Tegalsari', 'Simokerto', 'Genteng', 'Bubutan'],
    'Surabaya Timur' : ['Gubeng', 'Gunung Anyar', 'Sukolilo', 'Tambaksari', 'Mulyorejo', 'Rungkut', 'Tenggilis Mejoyo'],
    'Surabaya Barat' : ['Benowo', 'Pakal', 'Asemrowo', 'Sukomanunggal', 'Tandes', 'Sambikerep', 'Lakarsantri'],
    'Surabaya Utara' : ['Bulak', 'Kenjeran', 'Semampir', 'Pabean Cantian', 'Krembangan'],
    'Surabaya Selatan' : ['Wonokromo', 'Wonocolo', 'Wiyung', 'Karang Pilang', 'Jambangan', 'Gayungan', 'Dukuh Pakis', 'Sawahan']}
        
    global df
    df = pd.read_csv('places - updated.csv')

    wilayah = []

    for n, row in df.iterrows():
        wilayah.append(ambil_wilayah(n))
        
    df['wilayah'] = wilayah
    df.to_csv("places - complete.csv", index = False)
        
if __name__ == "__main__":
    main()