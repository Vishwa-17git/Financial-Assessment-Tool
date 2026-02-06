from cryptography.fernet import Fernet
import hashlib
import base64
from config import settings
import os


class EncryptionService:
    """Handle encryption/decryption for sensitive financial data"""
    
    def __init__(self):
        master_key = settings.encryption_master_key.encode()
        self.cipher_suite = Fernet(master_key)
        self.salt = hashlib.sha256("financial_health_tool_salt".encode()).digest()[:16]
    
    def encrypt_file(self, file_data: bytes, company_id: str, user_id: str) -> bytes:
        """
        Encrypt file data with company + user key derivation
        """
        
        # Derive file-specific key
        key_material = f"{company_id}:{user_id}:{os.urandom(16).hex()}".encode()
        derived_key = hashlib.pbkdf2_hmac(
            'sha256',
            key_material,
            self.salt,
            iterations=100000
        )
        
        # Create per-file cipher
        file_cipher = Fernet(base64.urlsafe_b64encode(derived_key[:32]))
        
        # Encrypt
        encrypted_data = file_cipher.encrypt(file_data)
        
        return encrypted_data
    
    def decrypt_file(self, encrypted_data: bytes, company_id: str, user_id: str) -> bytes:
        """
        Decrypt file (only authorized users can decrypt)
        """
        
        # TODO: Verify user has permission to decrypt this company's data
        # TODO: Audit log this access
        
        # For MVP, basic decryption
        return self.cipher_suite.decrypt(encrypted_data)
    
    def encrypt_field(self, plaintext: str, field_name: str) -> str:
        """Encrypt individual field (e.g., PAN, GSTIN)"""
        
        encrypted = self.cipher_suite.encrypt(plaintext.encode())
        return encrypted.decode()
    
    def decrypt_field(self, encrypted_text: str) -> str:
        """Decrypt individual field"""
        
        decrypted = self.cipher_suite.decrypt(encrypted_text.encode())
        return decrypted.decode()
