import pika
import json
import base64
import io
from docx import Document

# RabbitMQ Bağlantısı
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()
channel.queue_declare(queue='ai_task_queue')

# 1. ÖRNEK: TXT dosyasındaki promptu işleyen simülasyon fonksiyonu
def process_txt_prompt(file_bytes):
    try:
        # Byte verisini okunabilir metne çeviriyoruz
        text_content = file_bytes.decode('utf-8')
        
        # BURADA GERÇEK BİR LLM ÇAĞRISI OLABİLİR (Örn: OpenAI veya Gemini API)
        # prompt = f"Şu komutları yerine getir: {text_content}"
        # response = llm.generate(prompt)
        
        ai_result = f"YZ Yanıtı: '{text_content}' komutu analiz edildi ve başarıyla işlendi."
        return {"type": "txt_analysis", "html_output": f"<div><p>{ai_result}</p></div>"}
    except Exception as e:
        return {"error": str(e)}

# 2. ÖRNEK: Word (DOCX) dosyasını HTML'e dönüştüren fonksiyon
def process_word_to_html(file_bytes):
    try:
        # Hafızadaki byte verisini Word dökümanı olarak aç
        doc = Document(io.BytesIO(file_bytes))
        
        html_content = "<div class='ai-generated-document' style='padding: 20px; font-family: Arial;'>\n"
        
        # Paragrafları dönüp HTML tag'lerine çeviriyoruz
        for para in doc.paragraphs:
            text = para.text.strip()
            if text:
                # Eğer kalın yazılmışsa h2, normal text ise p etiketi verelim (Örnek bir YZ mantığı)
                if len(text) < 50 and text.istitle():
                    html_content += f"  <h2 style='color: #4f46e5;'>{text}</h2>\n"
                else:
                    html_content += f"  <p>{text}</p>\n"
                    
        html_content += "</div>"
        
        return {"type": "docx_to_html", "html_output": html_content}
    except Exception as e:
        return {"error": str(e)}

# Ana Dinleyici Fonksiyon
def on_request(ch, method, props, body):
    request_data = json.loads(body)
    file_name = request_data.get('file_name', '')
    user_role = request_data.get('user_role', 'Bilinmiyor')
    
    print(f" [.] Gelen Dosya: {file_name} (Rol: {user_role})")
    
    # Base64 formatında gelen dosyayı orijinal byte (ikili) formatına geri çevir
    file_bytes = base64.b64decode(request_data['file_data_base64'])
    
    result = {}
    
    # Dosya uzantısına göre yönlendirme yap
    if file_name.endswith('.txt'):
        result = process_txt_prompt(file_bytes)
    elif file_name.endswith('.docx'):
        result = process_word_to_html(file_bytes)
    else:
        result = {"error": "Desteklenmeyen dosya formatı. Sadece .txt veya .docx yükleyin."}

    # Sonucu RabbitMQ üzerinden Next.js'e geri gönder
    response = {
        "status": "success" if "error" not in result else "failed",
        "file_name": file_name,
        "ai_data": result
    }

    ch.basic_publish(
        exchange='',
        routing_key=props.reply_to,
        properties=pika.BasicProperties(correlation_id=props.correlation_id),
        body=json.dumps(response)
    )
    ch.basic_ack(delivery_tag=method.delivery_tag)
    print(" [x] Sonuç Node.js'e geri gönderildi.")

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue='ai_task_queue', on_message_callback=on_request)

print(" [x] YZ Dosya Analiz Servisi Dinliyor...")
channel.start_consuming()