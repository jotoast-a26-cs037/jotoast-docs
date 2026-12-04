import pandas as pd
U='data/'
d=pd.read_csv(U+'detail_transaksi.csv'); m=pd.read_csv(U+'menu.csv')
rusak=d[d.menu_id.isna()|d.qty.isna()]
d=d.dropna(subset=['menu_id','qty']).copy()
d['menu_id']=d.menu_id.astype(int)
d=d.merge(m,left_on='menu_id',right_on='id',how='left',suffixes=('','_m'))
d['laba']=d.subtotal-d.hpp*d.qty
d['tgl']=pd.to_datetime(d.tanggal)
d['jam_']=pd.to_datetime(d.jam,format='%H:%M:%S').dt.hour
d['hari']=d.tgl.dt.day_name()
# Q1
q1=d.groupby(['nama_menu','nama_kategori']).agg(porsi=('qty','sum'),omzet=('subtotal','sum'),laba=('laba','sum')).reset_index()
q1['margin%']=(q1.laba/q1.omzet*100).round(1)
q1.sort_values('laba',ascending=False).to_csv('q1_menu.csv',index=False)
kat=d.groupby('nama_kategori').agg(omzet=('subtotal','sum'),laba=('laba','sum'))
# Q2 (transaksi unik)
t=d.drop_duplicates('id_transaksi')
q2j=t.groupby('jam_').size(); q2h=t.groupby('hari').size()
q2h=q2h.reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'])
# harian
hr=t.groupby('tgl').size()
print('baris rusak',len(rusak),'| transaksi',t.id_transaksi.nunique(),'| omzet',int(d.subtotal.sum()),'| laba',int(d.laba.sum()))
print('\nTOP 5 LABA\n',q1.sort_values('laba',ascending=False).head(5)[['nama_menu','porsi','omzet','laba','margin%']].to_string(index=False))
print('\nTOP 5 PORSI\n',q1.sort_values('porsi',ascending=False).head(5)[['nama_menu','porsi','laba']].to_string(index=False))
print('\nMARGIN TERTINGGI (porsi>=50)\n',q1[q1.porsi>=50].sort_values('margin%',ascending=False).head(3)[['nama_menu','margin%']].to_string(index=False))
print('\nKATEGORI\n',kat.to_string())
print('\nJAM\n',q2j.to_dict()); print('\nHARI\n',q2h.to_dict())
print('\nrata2 transaksi/hari',round(hr.mean(),1),'min',hr.min(),'maks',hr.max())

# ===== Q3: TikTok (Overview.csv) =====
bln={'Januari':1,'Februari':2,'Maret':3,'April':4,'Mei':5,'Juni':6,'Juli':7,'Agustus':8,'September':9,'Oktober':10,'November':11,'Desember':12}
o=pd.read_csv(U+'Overview.csv')
p=o.Date.str.split(' ',expand=True); o['b']=p[1].map(bln); o['h']=p[0].astype(int)
# ASUMSI: data mulai 23 Nov 2025 dan berakhir 22 Nov 2026 (365 hari)
o['tgl']=pd.to_datetime(dict(year=o.b.apply(lambda x:2025 if x==11 and True else 0),month=o.b,day=o.h),errors='coerce')
yr=[];y=2025;prev=None
for b in o.b:
    if prev==12 and b==1:y+=1
    yr.append(y);prev=b
o['tgl']=pd.to_datetime(dict(year=yr,month=o.b,day=o.h))
o['Comments']=o.Comments.clip(lower=0)
o['hari']=o.tgl.dt.day_name(); o['bulan']=o.tgl.dt.to_period('M')
o['eng%']=(o.Likes+o.Comments+o.Shares)/o['Video Views'].replace(0,pd.NA)*100
print('\n== TIKTOK ==', o.tgl.min().date(), 's/d', o.tgl.max().date())
print('Total views',o['Video Views'].sum(),'| likes',o.Likes.sum(),'| shares',o.Shares.sum())
print('\nViews per bulan\n',o.groupby('bulan')['Video Views'].agg(['sum','mean']).round(0).to_string())
hh=o.groupby('hari')['Video Views'].mean().round(0).reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'])
print('\nRata2 views per hari\n',hh.to_dict())
print('\n5 hari views tertinggi\n',o.nlargest(5,'Video Views')[['tgl','Video Views','Likes','Shares']].to_string(index=False))
print('\nEngagement rata2 %',round(o['eng%'].mean(),2))
# hubungan views vs transaksi harian (Sep-Okt 2026)
j=pd.DataFrame({'tx':hr}).join(o.set_index('tgl')[['Video Views']],how='inner')
print('\nHari overlap',len(j),'| korelasi views vs transaksi',round(j.tx.corr(j['Video Views']),3))
j['v_kemarin']=j['Video Views'].shift(1)
print('korelasi views kemarin vs transaksi',round(j.tx.corr(j.v_kemarin),3))
o.to_csv('q3_tiktok_bersih.csv',index=False)
