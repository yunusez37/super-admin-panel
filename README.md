# 🚀 Super Admin & Microservice Architecture Panel

Bu proje; Next.js 16 (Frontend), Node.js RPC Worker (Backend/Microservice), RabbitMQ (Mesaj Kuyruğu) ve PostgreSQL/MySQL veritabanı mimarileri kullanılarak geliştirilmiş, Yapay Zeka (Gemini AI) destekli ve GrapesJS entegrasyonlu gelişmiş bir kurumsal yönetim panelidir.

---

## 🔗 1. Docker Container Uygulama Linkleri (Madde 2)
Konteynerlar `docker-compose up --build` komutu ile ayağa kalktıktan sonra aşağıdaki yerel bağlantılar üzerinden servislere erişebilirsiniz:

* **🖥️ Frontend Uygulama Paneli (Next.js):** [http://localhost:3005](http://localhost:3005)
* **🐇 RabbitMQ Yönetim Arayüzü (Management):** [http://localhost:15672](http://localhost:15672)  
  *(Kullanıcı Adı: `guest` | Şifre: `guest`)*
* **🐘 PostgreSQL Veritabanı Portu:** `localhost:5432`
* **🐬 MySQL Veritabanı Portu:** `localhost:3306`

---

## 💾 2. Örnek Veritabanı İmajları ve Şifreleri (Madde 3)
Projede hem PostgreSQL hem de MySQL imajları Docker Compose içerisine entegre edilmiştir. Veriler esnek yapı için JSONB/JSON olarak tutulmaktadır.

### PostgreSQL (Aktif Kullanılan) Kimlik Bilgileri:
* **Host:** `localhost` (Konteyner içi: `postgres`)
* **Veritabanı Adı:** `superadmin_db`
* **Kullanıcı Adı (User):** `root`
* **Şifre (Password):** `rootpassword`

### MySQL (Alternatif İmaj) Kimlik Bilgileri:
* **Host:** `localhost` (Konteyner içi: `mysql`)
* **Veritabanı Adı:** `superadmin_db_mysql`
* **Root Şifresi:** `rootpassword`
* **Normal Kullanıcı Adı:** `admin`
* **Normal Kullanıcı Şifresi:** `adminpassword`

---

## 👥 3. Örnek Kullanıcı ve Rol Tanımlamaları (Madde 4)
Sistemin dinamik kısıtlama ve rol mekanizmasını test etmek için `http://localhost:3005` adresindeki giriş ekranında aşağıdaki **Rol Adlarını** kullanabilirsiniz:

* **Rol Adı: `yonetici` (Tam Yetkili)**
  * *Erişim:* `OGRENCI_LISTESI`, `DOSYA_YUKLEME_EKRANI`
  * *Dosya Yükleme İzinleri:* `docx`, `txt`, `pdf`, `png`
  * *Özellik:* Word (`.docx`) yükleyip GrapesJS ile düzenleyebilir, `.txt` yükleyip Yapay Zeka'ya prompt gönderebilir.

* **Rol Adı: `yun` (Kısıtlı Kullanıcı)**
  * *Erişim:* `DOSYA_YUKLEME_EKRANI`
  * *Dosya Yükleme İzinleri:* `pdf`, `png`
  * *Özellik:* Sisteme Word veya TXT yüklemeye çalıştığında kısıtlama algoritması tarafından engellenir.

* **Rol Adı: `ogrenci` (Sadece Okuma)**
  * *Erişim:* `OGRENCI_LISTESI`
  * *CRUD Yetkileri:* Sadece `READ` yetkisine sahiptir.

---

## 📂 4. GitHub Proje Linki (Madde 5)
Projenin kaynak kodlarına, commit geçmişine ve Dockerfile detaylarına aşağıdaki bağlantıdan erişebilirsiniz:

* **📌 GitHub Repository:** [https://github.com/yunusez37]