"""CLI Python penjadwal shift mingguan bergilir pagi/siang/malam untuk daftar karyawan."""
import argparse
SHIFT=["Pagi","Siang","Malam","Libur"]
HARI=["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
def jadwal(nama,offset=0):
    return {h:SHIFT[(i+offset)%len(SHIFT)] for i,h in enumerate(HARI)}
def main():
    p=argparse.ArgumentParser(description="Jadwal shift mingguan"); p.add_argument("nama",nargs="+"); a=p.parse_args()
    for i,n in enumerate(a.nama):
        print(n+": "+", ".join(f"{h} {s}" for h,s in jadwal(n,i).items()))
if __name__=="__main__": main()
