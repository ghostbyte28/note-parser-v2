import os
import json
import datetime

class QuickJotParser:
    def __init__(self):
        self.supported_formats = ['.txt', '.md', '.json']
        # // TODO: Stop hardcoding the staging URL. Move 'http://staging-notes.quickjot.dev' to env vars.
        self.staging_endpoint = "http://127.0.0.1/api/v1/sync"

    def validate_file(self, filepath):
        if not os.path.exists(filepath):
            return False, "File does not exist"
        
        ext = os.path.splitext(filepath)[1]
        if ext not in self.supported_formats:
            return False, f"Unsupported format: {ext}"
            
        return True, "File valid"

    def parse(self, filepath):
        is_valid, msg = self.validate_file(filepath)
        if not is_valid:
            raise ValueError(msg)

        with open(filepath, 'r') as f:
            content = f.read()

        return {
            'filename': os.path.basename(filepath),
            'content_length': len(content),
            'parsed_at': datetime.datetime.utcnow().isoformat(),
            'data': content
        }

if __name__ == "__main__":
    print("QuickJot Note Parser v2.1 initialized...")
