const translations = {
      en: {
        localBadge:"● LOCAL · READ ONLY",languageLabel:"Language",eyebrow:"DEVICE PRIVACY CHECK",
        title:"Understand what your local traces can prove.",
        lead:"Inspect Claude Desktop files and logs for known Umber Finch and Glistening Summit indicators. The scanner reads local evidence only and does not contact a remote service.",
        c1label:"Umber Finch",c1value:"Evidence-based result",c1note:"Started · activated · report accepted · no trace",
        c2label:"Glistening Summit",c2value:"Separate indicator",c2note:"Shown independently; never changes the main verdict",
        c3label:"Privacy model",c3value:"No account or token",c3note:"No sign-in, cloud upload, telemetry or credential collection",
        scanTitle:"Run a local scan",scanDescription:"The scan is read-only. It checks the standard Claude Desktop locations for your operating system. No administrator account is requested.",
        run:"Run scan",scanning:"Scanning…",reportTitle:"Scan report",ready:"READY",complete:"COMPLETE",warning:"REVIEW",error:"ERROR",
        g1title:"Started",g1text:"A local record shows that the app requested permission. This alone does not mean the module ran.",
        g2title:"Activated",g2text:"A module-start or attestation trace indicates that the server supplied the activation key.",
        g3title:"Report accepted",g3text:"The third record indicates that the final report request succeeded.",
        g4title:"No trace / unclear",g4text:"Missing or incomplete records cannot prove that the check never ran.",
        privacy:"<strong>Private by design.</strong> The dashboard binds to 127.0.0.1 only. It has no login system because it is a local single-user tool; it does not request, store, or transmit passwords, API keys, OAuth tokens, or Claude session credentials.",
        footerLeft:"Extended edition maintained by Hamid Yarali",footerRight:"Independent project · Not affiliated with Anthropic",
        accepted:"Report accepted",activated:"Module activated",started:"Check started",noTrace:"No trace found",unable:"Could not check",failed:"Scan failed. See the local terminal for details."
      },
      fa: {
        localBadge:"● محلی · فقط خواندنی",languageLabel:"زبان",eyebrow:"بررسی حریم خصوصی دستگاه",
        title:"ببینید شواهد محلی دقیقاً چه چیزی را اثبات می‌کنند.",
        lead:"فایل‌ها و گزارش‌های Claude Desktop برای نشانه‌های شناخته‌شده Umber Finch و Glistening Summit بررسی می‌شوند. اسکنر فقط شواهد محلی را می‌خواند و به هیچ سرویس راه‌دوری متصل نمی‌شود.",
        c1label:"Umber Finch",c1value:"نتیجه مبتنی بر شواهد",c1note:"شروع‌شده · فعال‌شده · گزارش پذیرفته‌شده · بدون ردپا",
        c2label:"Glistening Summit",c2value:"نشانگر مستقل",c2note:"جداگانه نمایش داده می‌شود و نتیجه اصلی را تغییر نمی‌دهد",
        c3label:"مدل حریم خصوصی",c3value:"بدون حساب و توکن",c3note:"بدون ورود، بارگذاری ابری، تله‌متری یا جمع‌آوری اطلاعات ورود",
        scanTitle:"اجرای اسکن محلی",scanDescription:"اسکن فقط‌خواندنی است و مسیرهای استاندارد Claude Desktop را در سیستم‌عامل شما بررسی می‌کند. نیازی به دسترسی مدیر سیستم نیست.",
        run:"شروع اسکن",scanning:"در حال اسکن…",reportTitle:"گزارش اسکن",ready:"آماده",complete:"تکمیل شد",warning:"نیازمند بررسی",error:"خطا",
        g1title:"شروع‌شده",g1text:"یک رکورد محلی نشان می‌دهد برنامه درخواست مجوز کرده است؛ این موضوع به‌تنهایی به معنای اجرای ماژول نیست.",
        g2title:"فعال‌شده",g2text:"ردپای شروع ماژول یا مرحله attestation نشان می‌دهد کلید فعال‌سازی از سرور دریافت شده است.",
        g3title:"پذیرش گزارش",g3text:"رکورد سوم نشان می‌دهد درخواست نهایی گزارش با موفقیت انجام شده است.",
        g4title:"بدون ردپا / نامشخص",g4text:"نبودن یا ناقص‌بودن رکوردها اثبات نمی‌کند که بررسی هرگز اجرا نشده است.",
        privacy:"<strong>حریم خصوصی از ابتدا:</strong> داشبورد فقط روی 127.0.0.1 اجرا می‌شود. چون ابزار محلی و تک‌کاربره است سیستم ورود ندارد؛ هیچ گذرواژه، کلید API، توکن OAuth یا اعتبارنامه نشست Claude را درخواست، ذخیره یا ارسال نمی‌کند.",
        footerLeft:"نسخه توسعه‌یافته با نگه‌داری حمید یارعلی",footerRight:"پروژه مستقل · بدون وابستگی به Anthropic",
        accepted:"گزارش پذیرفته شد",activated:"ماژول فعال شده",started:"بررسی شروع شده",noTrace:"ردپایی یافت نشد",unable:"بررسی ممکن نبود",failed:"اسکن ناموفق بود. جزئیات را در ترمینال محلی ببینید."
      },
      zh: {
        localBadge:"● 本地 · 只读",languageLabel:"语言",eyebrow:"设备隐私检查",
        title:"了解本地痕迹能够证明什么。",
        lead:"检查 Claude Desktop 文件和日志中的 Umber Finch 与 Glistening Summit 已知指示。扫描器只读取本地证据，不连接任何远程服务。",
        c1label:"Umber Finch",c1value:"基于证据的结论",c1note:"已启动 · 已激活 · 报告已接受 · 未发现痕迹",
        c2label:"Glistening Summit",c2value:"独立指示",c2note:"单独显示，不会改变主要结论",
        c3label:"隐私模式",c3value:"无需账户或令牌",c3note:"不登录、不上传云端、不进行遥测或凭据收集",
        scanTitle:"运行本地扫描",scanDescription:"扫描为只读操作，将检查当前操作系统中的 Claude Desktop 标准目录。无需管理员权限。",
        run:"开始扫描",scanning:"正在扫描…",reportTitle:"扫描报告",ready:"就绪",complete:"完成",warning:"请查看",error:"错误",
        g1title:"已启动",g1text:"本地记录表明应用请求过许可；这本身并不意味着模块已经运行。",
        g2title:"已激活",g2text:"模块启动或证明记录表明服务器已提供激活密钥。",
        g3title:"报告已接受",g3text:"第三条记录表明最终报告请求已成功完成。",
        g4title:"无痕迹 / 不明确",g4text:"记录缺失或不完整，不能证明该检查从未运行。",
        privacy:"<strong>隐私优先。</strong>仪表板仅绑定到 127.0.0.1。由于这是本地单用户工具，因此没有登录系统；它不会请求、存储或传输密码、API 密钥、OAuth 令牌或 Claude 会话凭据。",
        footerLeft:"扩展版本维护者：Hamid Yarali",footerRight:"独立项目 · 与 Anthropic 无隶属关系",
        accepted:"报告已接受",activated:"模块已激活",started:"检查已启动",noTrace:"未发现痕迹",unable:"无法完成检查",failed:"扫描失败。请查看本地终端。"
      }
    };
    const byId = id => document.getElementById(id);
    let currentLanguage = "en";
    function setLanguage(language) {
      currentLanguage = translations[language] ? language : "en";
      const t = translations[currentLanguage];
      document.documentElement.lang = currentLanguage === "zh" ? "zh-CN" : currentLanguage;
      document.documentElement.dir = currentLanguage === "fa" ? "rtl" : "ltr";
      Object.keys(t).forEach(key => {
        const node = byId(key);
        if (!node) return;
        if (key === "privacy") node.innerHTML = t[key];
        else node.textContent = t[key];
      });
      byId("language").value = currentLanguage;
      if (byId("scanButton").disabled) byId("scanButton").textContent = t.scanning;
    }
    function resultLabel(data) {
      const t = translations[currentLanguage];
      const output = data.output || "";
      if (output.includes("IT RAN")) return {label:t.accepted, cls:"good"};
      if (output.includes("IT WAS ACTIVATED")) return {label:t.activated, cls:"good"};
      if (output.includes("IT STARTED")) return {label:t.started, cls:"warn"};
      if (output.includes("NO TRACE")) return {label:t.noTrace, cls:"warn"};
      return {label:t.unable, cls:"bad"};
    }
    byId("language").addEventListener("change", event => setLanguage(event.target.value));
    byId("scanButton").addEventListener("click", async () => {
      const button = byId("scanButton");
      const section = byId("resultSection");
      const badge = byId("statusBadge");
      const output = byId("output");
      const t = translations[currentLanguage];
      button.disabled = true;
      button.textContent = t.scanning;
      section.classList.add("visible");
      badge.className = "status";
      badge.textContent = t.ready;
      output.textContent = "";
      try {
        const response = await fetch("/api/scan", {
          method:"POST", headers:{"Content-Type":"application/json"}, body:"{}",
          cache:"no-store", credentials:"same-origin"
        });
        const data = await response.json();
        if (!response.ok || !data.ok) throw new Error(data.error || t.failed);
        output.textContent = data.output || t.unable;
        const result = resultLabel(data);
        badge.textContent = result.label;
        badge.className = "status " + result.cls;
      } catch (error) {
        output.textContent = error.message || t.failed;
        badge.textContent = t.error;
        badge.className = "status bad";
      } finally {
        button.disabled = false;
        button.textContent = translations[currentLanguage].run;
      }
    });
    setLanguage("en");
