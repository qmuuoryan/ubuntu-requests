#!/usr/bin/env python3
"""
Ubuntu-Inspired Image Fetcher
"I am because we are" - Ubuntu Philosophy

This script embodies Ubuntu principles by:
- Connecting respectfully to the global web community
- Handling failures with grace and understanding
- Organizing shared resources for community benefit
- Creating practical tools that serve real needs
"""

import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path
import time

def create_directory():
    """Create the Fetched_Images directory if it doesn't exist."""
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)
    return directory

def extract_filename_from_url(url):
    """Extract filename from URL or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(unquote(parsed_url.path))
    
    # If no filename is found in URL, generate one
    if not filename or '.' not in filename:
        timestamp = int(time.time())
        filename = f"image_{timestamp}.jpg"
    
    # Ensure the filename has an extension
    if '.' not in filename:
        filename += ".jpg"
    
    return filename

def validate_url(url):
    """Basic URL validation."""
    if not url.startswith(('http://', 'https://')):
        raise ValueError("URL must start with http:// or https://")
    return True

def fetch_image(url, directory):
    """
    Fetch image from URL and save to directory.
    Embodies Ubuntu principle of respectful community interaction.
    """
    try:
        # Validate URL
        validate_url(url)
        
        print(f"🌍 Connecting to the global community to fetch: {url}")
        
        # Make request with respectful headers
        headers = {
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Respectful Community Tool)'
        }
        
        response = requests.get(url, headers=headers, timeout=30, stream=True)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Verify content type
        content_type = response.headers.get('content-type', '').lower()
        if not any(img_type in content_type for img_type in ['image/', 'jpeg', 'jpg', 'png', 'gif', 'webp']):
            print(f"⚠️  Warning: Content type '{content_type}' may not be an image")
        
        # Extract filename
        filename = extract_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        # Handle filename conflicts gracefully
        counter = 1
        original_filepath = filepath
        while os.path.exists(filepath):
            name, ext = os.path.splitext(original_filepath)
            filepath = f"{name}_{counter}{ext}"
            counter += 1
        
        # Save image in binary mode
        print(f"💾 Saving image as: {filename}")
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        # Get file size for confirmation
        file_size = os.path.getsize(filepath)
        print(f"✅ Successfully downloaded image!")
        print(f"   📁 Location: {filepath}")
        print(f"   📊 Size: {file_size:,} bytes")
        print(f"   🤝 Ubuntu principle fulfilled: Community resource shared respectfully")
        
        return filepath
        
    except requests.exceptions.RequestException as e:
        print(f"🔗 Connection Error: {e}")
        print("💭 Ubuntu wisdom: Not all connections succeed, but we handle this with grace")
        return None
    except ValueError as e:
        print(f"❌ URL Error: {e}")
        return None
    except IOError as e:
        print(f"💿 File System Error: {e}")
        print("🤝 Ubuntu principle: We respect the limitations of our shared resources")
        return None
    except Exception as e:
        print(f"🌐 Unexpected Error: {e}")
        print("🧘 Ubuntu wisdom: We face the unknown with patience and understanding")
        return None

def main():
    """Main function embodying Ubuntu philosophy of community and sharing."""
    print("=" * 60)
    print("🌍 Ubuntu-Inspired Image Fetcher")
    print("💫 'I am because we are' - Ubuntu Philosophy")
    print("=" * 60)
    print()
    print("This tool connects you to the global community of shared resources,")
    print("fetches images respectfully, and organizes them for later appreciation.")
    print()
    
    # Create directory following Ubuntu principle of preparation
    try:
        directory = create_directory()
        print(f"📁 Prepared community space: {directory}/")
    except Exception as e:
        print(f"❌ Could not create directory: {e}")
        return
    
    # Get URL from user
    while True:
        print("\n" + "-" * 40)
        url = input("🔗 Please enter the image URL (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("\n🙏 Ubuntu farewell: Thank you for sharing this moment with our community")
            break
        
        if not url:
            print("⚠️  Please enter a valid URL")
            continue
        
        # Fetch the image
        result = fetch_image(url, directory)
        
        if result:
            print(f"\n🎉 Image successfully added to our community collection!")
        else:
            print(f"\n💙 Ubuntu understanding: This attempt didn't succeed, but our community endures")
        
        # Ask if user wants to continue
        continue_choice = input("\n🔄 Would you like to fetch another image? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes']:
            print("\n🌟 Ubuntu blessing: May your sharing spirit continue to grow")
            break

if __name__ == "__main__":
    main()