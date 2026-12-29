import subprocess, time
from pathlib import Path
from urllib.parse import quote
out=Path("/workspace/myanmar-route-research23/sources/mmbus")
out.mkdir(exist_ok=True)
pairs=[
("Pathein","Ngwe Saung","pathein_ngwe"),
("Pyay","Pathein","pyay_pathein"),
("Hpa-An","Kyaiktiyo","hpaan_kyaiktiyo"),
("Ye","Mawlamyine","ye_mawlamyine"),
("Bagan/Nyaung-U","Kalaw","bagan_kalaw"),
("Pathein","Thandwe","pathein_thandwe"),
("Bago","Hpa-An","bago_hpaan"),
("Bago","Nyaung Shwe(Inle)","bago_nyaungshwe"),
("Ye","Dawei","ye_dawei"),
("Dawei","Kawthaung","dawei_kawthaung"),
("Myeik","Bokpyin","myeik_bokpyin"),
("Thaton","Hpa-An","thaton_hpaan"),
("Mawlamyine","Myawaddy","mawlamyine_myawaddy"),
("Hpa-An","Dawei","hpaan_dawei"),
("Kyaiktiyo","Mawlamyine","kyaiktiyo_mawlamyine"),
("Magway","Bagan/Nyaung-U","magway_bagan"),
("Magway","Popa","magway_popa"),
("Mandalay","Popa","mandalay_popa"),
("Kyaukpadaung","Popa","kyaukpadaung_popa"),
("Mandalay","Tamu","mandalay_tamu"),
("Yangon","Tamu","yangon_tamu"),
("Katha","Bhamo","katha_bhamo"),
("Kalaw","Hsipaw","kalaw_hsipaw"),
("Thazi","Shwe Nyaung","thazi_shwenyaung"),
("Yangon","Nyaungdon","yangon_nyaungdon"),
("Taungoo","Meiktila","taungoo_meiktila"),
("Taungoo","Kalaw","taungoo_kalaw"),
("Mandalay","Shwebo","mandalay_shwebo"),
("Bagan/Nyaung-U","Magway","bagan_magway"),
("Pathein","Myaungmya","pathein_myaungmya"),
("Myanaung","Hinthada","myanaung_hinthada"),
("Yangon","Myaungmya","yangon_myaungmya"),
("Myingyan","Thazi","myingyan_thazi"),
("Mandalay","Madaya","mandalay_madaya"),
("Magway","Taungdwingyi","magway_taungdwingyi"),
("YeU","Monywa","yeu_monywa"),
("YeU","Shwebo","yeu_shwebo"),
("Shwebo","Kanbalu","shwebo_kanbalu"),
("Kawkareik","Yangon","kawkareik_yangon"),
("Pyay","Shwedaung","pyay_shwedaung"),
("Mandalay","Monywa","mandalay_monywa"),
("Taunggyi","Bagan/Nyaung-U","taunggyi_bagan"),
("Bagan/Nyaung-U","Pakokku","bagan_pakokku"),
("Mandalay","Pakokku","mandalay_pakokku"),
]
ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
limited=0
for src,dst,name in pairs:
    url=("https://www.mmbusticket.com/main/tripResultsFragment?sourceId="+quote(src)
         +"&destId="+quote(dst)+"&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express")
    dest=out/(name+".html")
    p=subprocess.run(["curl","-sL","-A",ua,"-H","HX-Request: true","--max-time","20","-o",str(dest),"-w","%{http_code} %{size_download}",url],capture_output=True,text=True)
    code=p.stdout.strip()
    print(name, code, flush=True)
    if code.startswith("429"):
        limited+=1
        if limited>=2:
            print("STOP repeated 429")
            break
        time.sleep(25)
    else:
        limited=0
        time.sleep(3)
