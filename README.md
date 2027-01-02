# مكتبي الملفات / Maktabi Files

تخصيص مفتوح المصدر لتطبيق LibreOffice Android: واجهة عربية وإنجليزية، ملفات
حديثة، أيقونة واسم خاصان، شريط دعم ثابت، وفتح ملفات PDF إضافة إلى مستندات
Word وExcel وPowerPoint. يعتمد التحرير والعرض على LibreOfficeKit المضمّن في
تطبيق LibreOffice Android ويعملان محليًا دون خادم Collabora Online.

هذا المستودع ينشر **مجموعة تعديلات قابلة للتطبيق** على مصدر LibreOffice، ولا
يضم محرّك LibreOffice كاملًا أو ملف APK جاهزًا. يحتفظ التخصيص بإشعارات المصدر
وترخيصه، ويغيّر معرّف التطبيق إلى `com.abdlaahmed1999abdla.maktabifiles`.

## البناء

1. استنسخ هذا المستودع ومصدر LibreOffice Android كاملًا، ثم ثبّت مصدر LibreOffice
   على الإصدار المحدد في [`UPSTREAM_COMMIT`](UPSTREAM_COMMIT):

   ```sh
   git clone https://github.com/abdlaahmed1999abdla-art/maktabi-files.git
   git clone https://github.com/LibreOffice/core.git LibreOffice-core
   git -C LibreOffice-core checkout "$(cat maktabi-files/UPSTREAM_COMMIT)"
   ```

2. طبّق التعديلات:

   ```sh
   ./maktabi-files/tools/apply-branding.sh LibreOffice-core
   ```

3. اتبع تعليمات البناء الرسمية في
   [android/README.md](https://github.com/LibreOffice/core/blob/master/android/README.md)
   و[دليل بناء Android](https://collaboraonline.github.io/post/build-code-android/).
   اختر نكهة Gradle `strippedUIEditing` لتضمين التحرير؛ يفعّل التخصيص وضع
   التحرير افتراضيًا في هذه النكهة.

يتطلب بناء المحرّك الأصلي SDK وNDK وأدوات البناء التي تحددها تعليمات LibreOffice؛
لا يمكن بناء APK كامل من هذا المستودع وحده. لم يُنتج APK في بيئة العمل الحالية.

## الترخيص والإشعارات

تعديلات ملفات Android المشتقة من LibreOffice منشورة بموجب MPL-2.0. راجع
[`LICENSE`](LICENSE) و[`NOTICE`](NOTICE) ومراجع المصدر المثبتة. لا يُعد هذا
المشروع إصدارًا رسميًا من LibreOffice أو Collabora.

---

This repository publishes a reproducible branding/localization patch for the
LibreOffice Android app, not the LibreOffice engine or a ready-to-install APK.
See the Arabic build and licensing instructions above.
