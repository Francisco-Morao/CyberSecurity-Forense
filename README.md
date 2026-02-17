# CyberSecurity-Forense

Digital forensics investigations repository containing three connected case studies involving steganography, system compromise analysis, and network traffic examination.

---

## First Investigation - Steganography and Hidden Communications

**Overview:**  
This investigation focuses on uncovering hidden data using steganography techniques. The case involves extracting concealed information from various media files including images, PDFs, and audio files.

**Key Evidence:**
- **Steganography Analysis:**
  - `RaceCar.png` - Primary image file containing hidden data
  - `hidden_RaceCar.png` - Extracted hidden image using LSB (Least Significant Bit) steganography
  - `hidden_steghide.pdf` - PDF file with steghide-encrypted content
  - `MingleGame.wav` - Audio file potentially containing hidden messages
  
- **Gang-Related Communications:**
  - `fst-gang.png` and `fst-gang-message-group.png` - Images showing gang communications
  
- **Code Evidence:**
  - `piece_code.txt` - Contains malicious code snippet revealing parking system manipulation:
    - Free parking for tester plates
    - Dynamic pricing fraud targeting tourists and non-PT license plates
    - Payment redirection to specific licensor ID (217)

**Tools & Artifacts:**
- ASCII/Hex conversion utilities
- Custom Python extraction script (`extract_imageRaceCar.py`)
- Various steganography detection methods (LSB, steghide)

**Deliverables:**
- Digital Forensics Report (PDF)
- Timeline analysis (XLSX, PDF)

---

## Second Investigation - System Compromise & Parking Scam

**Overview:**
This investigation involves analyzing a compromised system to uncover evidence of a large-scale parking scam operation. The investigation includes password recovery, SSH access analysis, Git repository examination, and email communications revealing fraudulent activities.

**Key Evidence:**

- **Authentication & Access:**
  - `Passwords.kdbx` - KeePass password database requiring recovery
  - SSH keys (`id_rsa_ssh.txt`, `csf-johnny_ssh.txt`, `muskyboi_ssh.txt`)
  - `bash_history.txt` - Command history revealing user activities
  - `known_hosts_ssh.txt` - SSH connection history

- **Communication Evidence:**
  - `mail.txt` - Critical email from whistleblower exposing MELE's "smart parking" fraud:
    - Rigged algorithm targeting tourists with inflated prices
    - Money laundering through shell company "Futuro Inteligente, Lda."
    - Physical evidence location: LockerLocky CTT IST Lisbon (Locker 03)
  - `group_msg.png` - Group messaging evidence
  - `reddit_post.png` - Public forum discussions

- **System & Development Artifacts:**
  - `Git1.log`, `Git2.log`, `Git3.log` - Repository change history
  - `firefox_logs.txt` - Browser activity
  - `places.sqlite` - Firefox browsing history database
  - `backup.sh`, `deploy.sh` - Deployment and backup scripts
  - `backup_cron.txt` - Scheduled backup jobs
  - `Invoice.pdf` - Financial documentation
  - `thebasement.09-23.log` - System logs from September 23rd

- **Recovery Tools:**
  - `backup_password.py` - Password recovery script
  - `recovered_uncompyle6.py` - Decompiled Python code
  - `scalpel.conf` - File carving configuration

**Deliverables:**
- Digital Forensic Report (PDF)
- Timeline analysis (XLSX)

---

## Third Investigation - Network Traffic Analysis

**Overview:**
This investigation analyzes captured network traffic to reconstruct communications, file transfers, and online activities related to the parking scam operation. The analysis covers multiple protocols including HTTP, FTP, and IRC.

**Key Evidence:**

- **ChatGPT Communications:**
  - 7 extracted ChatGPT conversation frames (frame numbers: 34824, 35331, 41130, 42940, 49537, 54584, 58178)
  - AI-assisted communications analysis
  - Custom extraction script: `read_chatgpt_responses.py`

- **FTP Transfers:**
  - `adelino.eml` - Email evidence transferred via FTP
  - `parking.db` - Database containing parking system data
  - `Re: Update for the Smart Algorithm` - Email from Duarte Calado (caladoduarte21@gmail.com) dated 2025-10-08

- **IRC Communications:**
  - `IRC_t1_Normal_Conversation1.txt` & `IRC_t1_Normal_Conversation2.txt` - Regular chat logs
  - `IRC_t1_Parking_Scam.txt` - Direct discussions about the parking scam
  - `IRC_t2_unfair payments.txt` - Evidence of payment manipulation
  - `IRC_t3_group_chat.txt` - Group coordination
  - `IRC_t3_phishing.txt` - Phishing campaign discussions

- **HTTP Traffic:**
  - Various website traffic captures

**Investigation Methods:**
- Network packet analysis
- Protocol reconstruction (HTTP, FTP, IRC)
- Conversation threading and timeline correlation
- Database extraction from FTP transfers

**Deliverables:**
- Digital Forensics Report (PDF)
- Timeline analysis (XLSX)
