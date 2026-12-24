# apps/api — Node.js backend (Express). Created in OPS/BE tickets.
----------------------------------------
# Argos API

ده الباك إند بتاع مشروع Argos.

مبني بـNode.js وExpress.

## التشغيل

ادخل فولدر الـapi:

```bash
cd apps/api
```

نزل الباكدجات:

```bash
npm install
```

اعمل ملف `.env` وحط فيه:

```text
PORT=3000
NODE_ENV=development
```

شغل السيرفر:

```bash
npm run dev
```

## التجربة

افتح في المتصفح:

```text
http://localhost:3000/api/health
```

المفروض يرجع:

```json
{
  "success": true,
  "data": { "status": "ok" }
}
```

أي route غلط هيرجع 404 بنفس شكل الأخطاء الموحد.

وكل request بيتسجل في التيرمينال بـpino.

## الفولدرات

- `config`: إعدادات الـenv والـlogger
- `routes`: تعريف الـroutes
- `controllers`: التعامل مع الـrequests
- `services`: منطق الشغل
- `models`: موديلات البيانات
- `validators`: التحقق من البيانات بـzod
- `middleware`: الـvalidation والـ404 والـerror handler
- `errors`: نوع الخطأ ApiError
- `utils`: أدوات مساعدة زي asyncHandler
