# Lightweight ERP

نظام ERP أولي يعتمد على Python و FastAPI مع قاعدة بيانات SQLAlchemy. يهدف هذا النموذج إلى توفير بنية بسيطة قابلة للتوسع للمبيعات والمخزون والمحاسبة.

## التشغيل محليًا

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## التشغيل باستخدام Docker

```bash
docker-compose up --build
```

سيكون التطبيق متاحًا على `http://localhost:8000`.

## النشر السحابي

يمكن نشر الصورة المبنية من ملف `Dockerfile` على أي مزود يدعم حاويات Docker مثل AWS ECS أو Google Cloud Run أو Azure Container Apps.

## هيكل الموديلات

- `Product`: إدارة الأصناف.
- `Customer`: إدارة العملاء.
- `Order` و `OrderLine`: إدارة المبيعات وربطها بالمخزون.
- `InventoryMove`: تسجيل حركات المخزون.
- `JournalEntry`: قيود محاسبية أساسية.

## الاختبارات

لتشغيل الاختبارات:

```bash
pytest
```
