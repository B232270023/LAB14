# Ажил 3

AI туслах: локал Qwen2.5-0.5B-Instruct (onnx-community, q4), Transformers.js, 2026-12-14. Генерацид сүлжээгээр өгөгдөл илгээгээгүй.

## Prompt 1

**System**

You are a software QA assistant. Be concise.

**User**

```text
You are helping with a Playwright regression test. The previous CSS selector #loginBtn timed out because the login button no longer has an ID. Inspect the following replacement HTML and propose one CSS selector for the login submit button. Answer with the selector, your confidence, and a short reason why it matches that button. Do not use IDs.

<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

### Түүхий хариулт

```css
#loginSubmitButton
```
### Confidence: High
### Reason: This selector directly targets the button element within the form container, which is the expected location of the login submit button in this HTML structure. It ensures that the button remains functional even after the ID is removed, thus avoiding timing out due to the absence of an ID.

Санал болгосон ID DOM-д байхгүй тул хэрэглэхээс өмнө хасав.

## Prompt 2

**System**

You are a software QA assistant. Be concise.

**User**

```text
In this HTML no element has id="loginSubmitButton". Compare the following options for locating the login submit button: A. #loginSubmitButton; B. form.auth-form button[type="submit"]; C. form.login button.account. Choose the CSS selector that matches the shown DOM and explain your confidence by citing observed attributes. Do not invent any attributes.

<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

### Түүхий хариулт

The correct CSS selector to find the login submit button is:

B. form.auth-form button[type="submit"]

This selector will match the button with the ID "btn-login", which contains the submit button element. The button should be directly under the form element, so it's likely to have an ID as well.

B сонголт DOM-д тохирсон. Тайлбарт дурдсан btn-login ID байхгүй. CSS нь auth-form class болон submit төрлийн товч дээр тогтож байгааг Playwright-аар батлав.

## Хариулт ирээгүй оролдлогууд

2026-12-14-нд Claude Code (`haiku` alias), OpenCode (`opencode/mimo-v2.5-free` болон `opencode/deepseek-v4.1-flash-free`)-д дараах prompt-ыг demo-v2.html-ийн бүтэн DOM-той ашиглахыг оролдов.

> Playwright QA experiment on local synthetic HTML. The former button selector #loginBtn no longer exists. Suggest a replacement CSS selector, its confidence and limits. Respond in Mongolian. DOM:

DOM нь дээрх prompt-уудтай ижил. Claude API кредит хүрэлцээгүй, MiMo загвар тухайн хүсэлтэд боломжгүй, DeepSeek-ийн үнэгүй хэрэглээний хязгаар дууссан тул тэднээс локаторын санал гараагүй.
