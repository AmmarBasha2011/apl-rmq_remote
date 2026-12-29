Last updated: 2026-12-08

# مكتبة rmq_remote للغة APL

مكتبة remote للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `remote`.

## التثبيت

```
عمار مكتبة تحميل rmq_remote
```

أو من داخل مشروعك:

```apl
استورد remote
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `remote`، فلازم تكون متسطبة:

```
pip install rmq-remote
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريموت_برودوسير_ريموت_استدعاء` | `remote.producer.remote_call` | دالة |
| `ريموت_برودوسير_ريموت_تاسك` | `remote.producer.remote_task` | دالة |
| `ريموت_برودوسير_ريموت_تاسك_رد_نداء` | `remote.producer.remote_task_callback` | دالة |
| `ريموت_برودوسير_ريموت_رد_نداء` | `remote.producer.remote_callback` | دالة |
| `ريموت_برودوسير_ينيت_تشانيل_بول` | `remote.producer.init_channel_pool` | دالة |
| `ريموت_كونسومير_ريموت_كونسومير` | `remote.consumer.RemoteConsumer` | دالة |
| `ريموت_كونسومير_ريموت_كونسومير_استهلك` | `remote.consumer.RemoteConsumer.consume` | دالة |
| `ريموت_كونسومير_ريموت_كونسومير_كانسيل` | `remote.consumer.RemoteConsumer.cancel` | دالة |
| `ريموت_كونسومير_ريموت_كونسومير_كويوي_اسم` | `remote.consumer.RemoteConsumer.queue_name` | دالة |
| `ريموت_وتيل_فيريفي_ريموت_رد_نداء_سيجناتور` | `remote.util.verify_remote_callback_signature` | دالة |
| `ريموت_وتيل_كالابل_حسب_فقن` | `remote.util.callable_by_fqn` | دالة |
