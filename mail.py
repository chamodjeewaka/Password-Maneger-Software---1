import smtplib
import ssl
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText  #For HTML mail
from email.mime.multipart import MIMEMultipart  #For HTML mail

load_dotenv()  #For environment varible

class sending_mail():
    def __init__(self,web,username,password):
        # 1. Email Credentials and Settings
        sender_email = os.getenv("EMAIL_USER")
        sender_password = os.getenv("EMAIL_PASS")
        receiver_email = os.getenv("RECEIVER_EMAIL")

        # 2. Create the Email Message
        msg = MIMEMultipart()   #HTML walata
        msg['Subject'] = f"Your Username and Password"
        msg['From'] = sender_email
        msg['To'] = receiver_email

        # The body of the email
        html_content =f"""\
                        <html>
                          <body style="margin:0; padding:0; background-color:#f4f6f8;
                                        font-family: 'Segoe UI', Arial, sans-serif;">
                            <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
                                   style="background-color:#f4f6f8; padding:40px 0;">
                              <tr>
                                <td align="center">
                                  <table role="presentation" width="480" cellpadding="0" cellspacing="0"
                                         style="background:#ffffff; border-radius:12px; overflow:hidden;
                                                box-shadow:0 4px 18px rgba(0,0,0,0.08);">
                     
                                    <!-- Header -->
                                    <tr>
                                      <td style="background: linear-gradient(135deg,#6C63FF,#4A47D5);
                                                 padding:32px; text-align:center;">
                                        <h1 style="color:#ffffff; margin:0; font-size:22px;
                                                   letter-spacing:0.5px;">
                                          🔐 Account Credentials
                                        </h1>
                                      </td>
                                    </tr>
                     
                                    <!-- Body -->
                                    <tr>
                                      <td style="padding:32px;">
                                        <p style="color:#333333; font-size:15px; line-height:1.6; margin-top:0;">
                                          Hello! Please use the credentials below to access
                                          your {web} account.
                                        </p>
                     
                                        <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
                                               style="margin:24px 0; border-collapse:separate; border-spacing:0 12px;">
                                          <tr>
                                            <td style="background:#f4f6ff; border-radius:8px; padding:16px 20px;
                                                       border-left:4px solid #6C63FF;">
                                              <span style="display:block; font-size:12px; color:#8a8a8a;
                                                           text-transform:uppercase; letter-spacing:0.5px;">
                                                Username
                                              </span>
                                              <span style="display:block; font-size:17px; color:#222222;
                                                           font-weight:600; margin-top:4px;">
                                                {username}
                                              </span>
                                            </td>
                                          </tr>
                                          <tr>
                                            <td style="background:#fff4f4; border-radius:8px; padding:16px 20px;
                                                       border-left:4px solid #FF6B6B;">
                                              <span style="display:block; font-size:12px; color:#8a8a8a;
                                                           text-transform:uppercase; letter-spacing:0.5px;">
                                                Password
                                              </span>
                                              <span style="display:block; font-size:17px; color:#222222;
                                                           font-weight:600; margin-top:4px;">
                                                {password}
                                              </span>
                                            </td>
                                          </tr>
                                        </table>
                     
                                        <p style="color:#888888; font-size:13px; line-height:1.6;">
                                          ⚠️ This is confidential information. Please do not
                                          share it with anyone. We recommend changing your
                                          password after logging in.
                                        </p>
                                      </td>
                                    </tr>
                     
                                    <!-- Footer -->
                                    <tr>
                                      <td style="background:#fafafa; padding:20px 32px; text-align:center;">
                                        <p style="color:#aaaaaa; font-size:12px; margin:0;">
                                          © 2026 Chamod Jeewaka. All rights reserved.
                                        </p>
                                      </td>
                                    </tr>
                     
                                  </table>
                                </td>
                              </tr>
                            </table>
                          </body>
                        </html>
    """

        msg.attach(MIMEText(html_content, 'html'))

        # 3. Send the Email securely
        context = ssl.create_default_context()

        # Use port 465 for SSL (or 587 for TLS)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)






