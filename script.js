
const cameraBtn = document.getElementById("cameraBtn");
const cameraStatus = document.getElementById("cameraStatus");

const sendBtn = document.getElementById("sendBtn");
const sendStatus = document.getElementById("sendStatus");

let cameraPermission = "not_tested";

// اختبار إذن الكاميرا بموافقة المستخدم
cameraBtn.addEventListener("click", async () => {
    cameraStatus.textContent = "جارٍ طلب الإذن...";

    if (!navigator.mediaDevices?.getUserMedia) {
        cameraStatus.textContent =
            "المتصفح لا يدعم اختبار الكاميرا أو الاتصال غير آمن.";
        return;
    }

    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: true,
            audio: false
        });

        // إيقاف الكاميرا فور التحقق من الإذن
        stream.getTracks().forEach(track => track.stop());

        cameraPermission = "granted";
        cameraStatus.textContent = "تم منح الإذن بنجاح، ولم يتم التقاط أي صورة.";
    } catch (error) {
        cameraPermission = error.name === "NotAllowedError"
            ? "denied"
            : "unavailable";

        cameraStatus.textContent =
            "لم يتم منح الإذن أو تعذر الوصول إلى الكاميرا.";
    }
});

// إرسال نتيجة الاختبار التجريبية
sendBtn.addEventListener("click", async () => {
    sendStatus.textContent = "جارٍ إرسال النتيجة...";

    const data = {
        browser: "Browser test",
        platform: "Web browser",
        camera_permission: cameraPermission
    };

    try {
        const response = await fetch("/api/results", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error("Request failed");
        }

        sendStatus.textContent = "تم إرسال النتيجة بنجاح.";
    } catch (error) {
        sendStatus.textContent =
            "تعذر الاتصال بالخادم. تحقق من تشغيل Flask.";
    }
});
