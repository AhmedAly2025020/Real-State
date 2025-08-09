from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# الكود HTML الكامل لصفحتك
# يجب أن يكون هذا الكود بين علامات اقتباس ثلاثية
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>التميز العقاري - تواصل معنا</title>
    
    <script src="https://cdn.tailwindcss.com"></script>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Almarai:wght@300;400;700&family=Cormorant+Garamond:wght@400;600;700&display=swap" rel="stylesheet">

    <style>
        body {
            font-family: 'Almarai', sans-serif;
        }
        .font-display {
            font-family: 'Cormorant Garamond', serif;
        }
        #background-video {
            position: fixed;
            right: 0;
            bottom: 0;
            min-width: 100%;
            min-height: 100%;
            width: auto;
            height: auto;
            z-index: -100;
            object-fit: cover;
            filter: brightness(0.75) contrast(1.1) saturate(1.2) blur(2px);
; /* سطوع أعلى قليلاً */
        }
        .form-input:focus, #gemini-keywords:focus {
            outline: none;
            box-shadow: 0 0 0 2px rgba(212, 175, 55, 0.7);
            border-color: rgba(212, 175, 55, 0.9);
        }
        .initial-hidden {
            opacity: 0;
            transform: translateY(30px);
            transition: opacity 0.8s ease-out, transform 0.8s ease-out;
        }
        .is-visible {
            opacity: 1;
            transform: translateY(0);
        }
        ::-webkit-scrollbar {
            width: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #1a1a1a;
        }
        ::-webkit-scrollbar-thumb {
            background-color: #D4AF37;
            border-radius: 10px;
            border: 2px solid #1a1a1a;
        }
        ::-webkit-scrollbar-thumb:hover {
            background-color: #b89b34;
        }
        /* Spinner for loading state */
        .loader {
            border: 2px solid #f3f3f3;
            border-top: 2px solid #D4AF37;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            animation: spin 1s linear infinite;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        /* Glow effect for updated textarea */
        .glow-effect {
            animation: glow 1.5s ease-out;
        }
        @keyframes glow {
            0% { box-shadow: 0 0 0 0px rgba(212, 175, 55, 0); }
            50% { box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.5); }
            100% { box-shadow: 0 0 0 0px rgba(212, 175, 55, 0); }
        }
        /* Style for select dropdown options */
        select option {
            background: #1f2937; /* bg-gray-800 */
            color: white;
        }
    </style>
</head>
<body class="bg-black text-white overflow-x-hidden">

   <video autoplay muted loop id="background-video">
    <source src="{{ url_for('static', filename='x.mp4') }}" type="video/mp4">
    Your browser does not support the video tag.
</video>

    <div class="min-h-screen flex flex-col items-center justify-center p-4">
        
        <div id="form-container" class="initial-hidden w-full max-w-lg bg-black bg-opacity-60 backdrop-blur-lg rounded-2xl shadow-2xl p-8 md:p-12 border border-gray-700">
            
            <div class="text-center mb-8">
                <h1 id="title" class="font-display text-4xl md:text-5xl font-bold text-white mb-2" style="letter-spacing: 1px;">
                  ✨  Live where you invest . Invest where you live ✨
                </h1>
                <p id="subtitle" class="text-gray-300 text-lg">
                    Secure your spot in exclusive real estate opportunities
                </p>
            </div>

            <form id="lead-form" class="space-y-6" action="/submit" method="post">
                <div class="relative form-field initial-hidden">
                    <label for="name" class="absolute -top-3 right-4 bg-black px-2 text-sm text-gray-400">اسم حضرتك </label>
                    <input type="text" id="name" name="name" required class="form-input w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-3 text-white transition-all duration-300">
                </div>
                <div class="relative form-field initial-hidden">
                    <label for="email" class="absolute -top-3 right-4 bg-black px-2 text-sm text-gray-400">بريد  الإلكتروني</label>
                    <input type="email" id="email" name="email" required class="form-input w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-3 text-white transition-all duration-300">
                </div>
                <div class="relative form-field initial-hidden">
                    <label for="phone" class="absolute -top-3 right-4 bg-black px-2 text-sm text-gray-400">رقم هاتف </label>
                    <input type="tel" id="phone" name="phone" required class="form-input w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-3 text-white transition-all duration-300">
                </div>
                
                <div class="relative form-field initial-hidden">
                    <label for="budget" class="absolute -top-3 right-4 bg-black px-2 text-sm text-gray-400">اختر الميزانية ؟ (اختياري) </label>
                    <select id="budget" name="budget" class="form-input w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-3 text-white transition-all duration-300 appearance-none">
                        <option value="">اختر الميزانية</option>
                        <option value="3-5m">3 - 5 مليون</option>
                        <option value="5-10m">5 - 10 مليون</option>
                        <option value="10m+">10 مليون فأكثر</option>
                    </select>
                    <div class="pointer-events-none absolute inset-y-0 left-0 flex items-center px-4 text-gray-400">
                        <svg class="fill-current h-4 w-4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"/></svg>
                    </div>
                </div>

                <div class="form-field initial-hidden space-y-3">
                    <label for="gemini-keywords" class="text-sm text-gray-300">مستشارك العقاري الفوري
                   </label>
                     <div class="flex gap-2">
                        <input type="text" id="gemini-keywords" placeholder="صف عقارك ( فيلا عالبحر)                        class="w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-2 text-black transition-all duration-300">
                        <button type="button" id="generate-message-btn" class="bg-gray-700 hover:bg-gray-600 text-white font-bold py-2 px-4 rounded-lg transition-colors duration-300 flex items-center justify-center">
                            <span id="btn-text">إنشاء</span>
                            <div id="loader" class="loader hidden"></div>
                        </button>
                    </div>
                </div>

                <div class="relative form-field initial-hidden">
                    <label for="message" class="absolute -top-3 right-4 bg-black px-2 text-sm text-gray-400">رسالتك</label>
                    <textarea id="message" name="message" rows="4" class="form-input w-full bg-transparent border-2 border-gray-600 rounded-lg px-4 py-3 text-white transition-all duration-300 resize-none"></textarea>
                </div>

                <div id="submit-button-container" class="form-field initial-hidden">
                    <button type="submit" class="w-full bg-gradient-to-r from-yellow-500 to-amber-400 text-black font-bold text-lg py-4 rounded-lg shadow-lg hover:shadow-xl hover:scale-105 transform transition-all duration-300 ease-in-out">
                        إرسال الطلب
                    </button>
                </div>
            </form>
            
            <div id="success-message" class="hidden text-center py-8">
                <svg class="mx-auto h-16 w-16 text-green-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <h2 class="font-display text-3xl text-white mt-4">تم الاستلام بنجاح</h2>
                <p class="text-gray-300 mt-2">شكراً لاهتمامك. سيتواصل معك أحد مستشارينا قريباً.</p>
            </div>
        </div>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', () => {
            const formContainer = document.getElementById('form-container');
            // Select all form fields to apply sequential animation
            const formFields = document.querySelectorAll('.form-field');
            const leadForm = document.getElementById('lead-form');
            const successMessage = document.getElementById('success-message');
            const generateBtn = document.getElementById('generate-message-btn');
            const keywordsInput = document.getElementById('gemini-keywords');
            const messageTextarea = document.getElementById('message');
            const loader = document.getElementById('loader');
            const btnText = document.getElementById('btn-text');
            // --- NEW: SCRIPT URL and API KEY ---
            const scriptURL = 'https://script.google.com/macros/s/AKfycbx7BIjwV0Xs6I2a7mpzXYlO7uIHXDmOLxF3ma_HAqFHRit4Evexre1pCCrGo9FpublC/exec'; // 👈 ✅ لقد قمت بلصق الرابط هنا
            const apiKey = 'AIzaSyD2oeQlBdiiiD8i0_B9PmwHRY_SILxkloE'; // 👈 لا تنس وضع مفتاح Gemini API هنا لاحقاً


            // Function to show/hide loader
            const showLoader = (show) => {
                loader.classList.toggle('hidden', !show);
                btnText.classList.toggle('hidden', show);
            };

            // Animate form appearance
            setTimeout(() => {
                formContainer.classList.add('is-visible');
            }, 100);

            // Use Intersection Observer to trigger animations when the form is visible
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        // Apply sequential animation to all form fields
                        formFields.forEach((field, index) => {
                            setTimeout(() => {
                                field.classList.add('is-visible');
                            }, index * 200); // Increased delay for a more noticeable effect
                        });
                        observer.unobserve(entry.target); // Stop observing after animation
                    }
                });
            }, { threshold: 0.1 });
            observer.observe(formContainer);

            // Handle Gemini message generation
            generateBtn.addEventListener('click', async () => {
                const keywords = keywordsInput.value.trim();
                if (!keywords) {
                    keywordsInput.classList.add('border-red-500');
                    setTimeout(() => keywordsInput.classList.remove('border-red-500'), 1500);
                    return;
                }
                
                showLoader(true);
                messageTextarea.value = 'جاري إنشاء رسالة مخصصة...';

                const prompt = `أنت عميل ثري ومثقف تبحث عن عقار فخم. اكتب رسالة قصيرة وأنيقة باللغة العربية لا تزيد عن 40 كلمة، تعبر فيها عن اهتمامك بناءً على هذه الكلمات الرئيسية: '${keywords}'. اجعل الرسالة احترافية وموجزة.`;
                
                try {
                    const chatHistory = [{ role: "user", parts: [{ text: prompt }] }];
                    const payload = { contents: chatHistory };
                    const apiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent?key=${apiKey}`;
                    
                    const response = await fetch(apiUrl, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(payload)
                    });

                    if (!response.ok) {
                        throw new Error(`API request failed with status ${response.status}`);
                    }

                    const result = await response.json();
                    
                    if (result.candidates && result.candidates.length > 0 && result.candidates[0].content.parts[0].text) {
                        const generatedText = result.candidates[0].content.parts[0].text;
                        messageTextarea.value = generatedText.replace(/["*]/g, ''); // Clean up response
                        messageTextarea.classList.add('glow-effect');
                        setTimeout(() => messageTextarea.classList.remove('glow-effect'), 1500);
                    } else {
                        messageTextarea.value = 'عذراً، لم نتمكن من إنشاء الرسالة. يرجى المحاولة مرة أخرى.';
                    }

                } catch (error) {
                    console.error('Error calling Gemini API:', error);
                    messageTextarea.value = 'حدث خطأ أثناء الاتصال. يرجى التحقق من اتصالك بالإنترنت.';
                } finally {
                    showLoader(false);
                }
            });

            // Handle form submission
            leadForm.addEventListener('submit', async (e) => {
                e.preventDefault(); 
                
                const formData = new FormData(leadForm);
                const data = Object.fromEntries(formData.entries());

                try {
                    // Send data to Google Apps Script
                    const response = await fetch(scriptURL, {
                        method: 'POST',
                        body: formData
                    });

                    if (!response.ok) {
                        throw new Error(`Server responded with status ${response.status}`);
                    }

                    // Animate form disappearance and show success message
                    formContainer.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
                    formContainer.style.opacity = '0';
                    formContainer.style.transform = 'scale(0.95)';

                    setTimeout(() => {
                        leadForm.classList.add('hidden');
                        successMessage.classList.remove('hidden');
                        formContainer.style.opacity = '1';
                        formContainer.style.transform = 'scale(1)';
                    }, 500);

                } catch (error) {
                    console.error('Error during form submission:', error);
                    alert('حدث خطأ أثناء إرسال البيانات. يرجى المحاولة مرة أخرى.');
                }
            });
        });
    </script>

</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # استقبال البيانات من النموذج
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        budget = request.form.get('budget')
        message = request.form.get('message')

        # هنا يمكنك معالجة البيانات:
        # مثلاً، حفظها في قاعدة بيانات، إرسالها عبر البريد الإلكتروني، أو طباعتها
        print("Received form submission:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Budget: {budget}")
        print(f"Message: {message}")
        print("-" * 30)

        # إعادة توجيه المستخدم إلى نفس الصفحة بعد الإرسال
        # هذا يمنع إعادة إرسال البيانات عند تحديث الصفحة
        return redirect(url_for('home'))

    # عرض الصفحة في حالة طلب GET
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)