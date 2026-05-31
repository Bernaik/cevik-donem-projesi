# LLM Hikaye Video Oluşturucu

Bu proje, kullanıcının girdiği konuya göre prompt ve hikaye oluşturan, hikayeyi veritabanına kaydeden, hikayeye uygun görselleri gösteren, hikayeyi sese dönüştüren ve görseller ile sesi birleştirerek altyazılı video oluşturan Flask tabanlı bir web uygulamasıdır.

## Kullanılan Teknolojiler
- Python
- Flask
- SQLite
- gTTS
- MoviePy
- HTML/CSS

## Proje Storyleri
1. LLM ile program içerisinden prompt oluşturma
2. Oluşan hikayenin veritabanına kaydedilmesi
3. Hikaye temelli en az 3 görsel oluşturulması
4. Hikayenin sese dönüştürülmesi
5. Ses ve görseller ile video oluşturulması
6. Görsel geçişlerinde efekt eklenmesi
7. Videoya altyazı eklenmesi
8. Scrum board ve story point kullanılması

## Çalıştırma
```bash
pip install -r requirements.txt
python app.py