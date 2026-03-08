#!/usr/bin/env python3
"""
LinkedIn Daily Quote Automation
Generates and posts business/management quotes to LinkedIn daily
"""

import os
import json
import random
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import requests

# List of 100+ business and management quotes
QUOTES = [
    "Your current results are a perfect mirror of your current actions. If you don't like what you see, change what you do.",
    "The best time to plant a tree was 20 years ago. The second best time is now.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "The only way to do great work is to love what you do.",
    "Innovation distinguishes between a leader and a follower.",
    "Life is what happens when you're busy making other plans.",
    "The future belongs to those who believe in the beauty of their dreams.",
    "It is during our darkest moments that we must focus to see the light.",
    "The only impossible journey is the one you never begin.",
    "In the middle of difficulty lies opportunity.",
    "Success usually comes to those who are too busy to be looking for it.",
    "The way to get started is to quit talking and begin doing.",
    "Don't let yesterday take up too much of today.",
    "You learn more from failure than from success.",
    "It's not whether you get knocked down, it's whether you get up.",
    "If you are working on something that you really care about, you don't have to be pushed. The vision pulls you.",
    "People who are crazy enough to think they can change the world, are the ones who do.",
    "Failure is simply the opportunity to begin again, this time more intelligently.",
    "The only limit to our realization of tomorrow will be our doubts of today.",
    "Do something today that your future self will thank you for.",
    "Great things never came from comfort zones.",
    "Dream it. Wish it. Do it.",
    "Success doesn't just find you. You have to go out and get it.",
    "Great success is built on great effort and persistence.",
    "The secret to success is to focus on goals, not obstacles.",
    "Success is the sum of small efforts repeated day in and day out.",
    "Don't watch the clock; do what it does. Keep going.",
    "The road to success and the road to failure are almost exactly the same.",
    "Success is walking from failure to failure with no loss of enthusiasm.",
    "Your limitation—it's only your imagination. Push beyond limits.",
    "The masters of today were once the idiots of yesterday.",
    "Wake up with determination. Go to bed with satisfaction.",
    "Do the best you can until you know better.",
    "Everything you want is on the other side of fear.",
    "Success is not how high you have climbed, but how you make a positive difference.",
    "Quality is not an act, it is a habit.",
    "Excellence is not a destination, it's a continuous journey.",
    "Believe you can and you're halfway there.",
    "What you do today can improve all your tomorrows.",
    "The difference between who you are and who you want to be is what you do.",
    "Excellence is not a skill, it's an attitude.",
    "Strive for progress, not perfection.",
    "The only person you should try to be better than is the person you were yesterday.",
    "Your passion is waiting for your courage to catch up.",
    "Don't aim for success if you want it; just do what you love and believe in.",
    "Opportunity is missed by most people because it is dressed in overalls and looks like work.",
    "The only way to impossible is to never try.",
    "Success is not the key to happiness. Happiness is the key to success.",
    "Every moment is a fresh beginning.",
    "Small progress is still progress.",
    "You are never too old to set another goal or to dream a new dream.",
    "The future is created by what you do today, not tomorrow.",
    "Success is defined by those who pursue it with passion.",
    "Courage is not the absence of fear, but rather the assessment that something else is more important.",
    "Your work is going to fill a large part of your life.",
    "The way to get started is to quit talking and begin doing.",
    "Don't be afraid to give up the good to go for the great.",
    "Be yourself; everyone else is already taken.",
    "Success is a journey, not a destination.",
    "Believe in yourself. You are braver than you think, more talented than you know.",
    "Your limitation—it's only your imagination.",
    "Great things happen when you combine hard work with determination.",
    "The best revenge is massive success.",
    "Success is not just about making money. It's about making a difference.",
    "You don't need to be great to start, but you need to start to be great.",
    "The only failure is failing to try.",
    "Success is the progressive realization of a worthy goal.",
    "Your education is a dress rehearsal for a life that is yours to lead.",
    "Do not wait for leaders; do it alone, person to person.",
    "The key to success is to focus on goals, not obstacles.",
    "Excellence is a habit, not an act.",
    "You are the only one who can limit yourself.",
    "Success comes to those who work the hardest and believe the strongest.",
    "The difference between ordinary and extraordinary is that little extra.",
    "Your only limit is your determination.",
    "Don't stop when you're tired. Stop when you're done.",
    "Success is not final; failure is not fatal.",
    "The world needs what you have to offer.",
    "You have within you right now everything you need to deal with whatever the world throws at you.",
    "Your potential is endless. Your excuse is invalid.",
    "Great minds discuss ideas; average minds discuss events; small minds discuss people.",
    "The only impossible journey is the one you never begin.",
    "Success is not about being the best. It's about being better than you were before.",
    "Your vision will become clear only when you look into your heart.",
    "The greatest glory in living lies not in never falling, but in rising every time we fall.",
    "Success is not achieved by wishful thinking, but by determined action.",
    "You become what you believe you can become.",
    "The path to success is to take massive, determined action.",
    "Don't let success go to your head; let failure go to your heart.",
    "Your habits will determine your future.",
    "Success is a state of mind; if you think you can, you can.",
    "The only person who can stop you is you, and only you can push you forward.",
    "Excellence is not an accomplishment, it's a habit.",
    "Your life is a direct reflection of your choices."
]

def generate_quote_image(quote, image_path="quote_image.png"):
    """
    Generate an image with the quote in black background and white text
    Size: 1200x628 (LinkedIn standard post size)
    """
    width, height = 1200, 628
    background_color = (0, 0, 0)  # Black
    text_color = (255, 255, 255)  # White
    
    # Create image
    image = Image.new('RGB', (width, height), background_color)
    draw = ImageDraw.Draw(image)
    
    # Try to use a nice font, fallback to default if not available
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
    except:
        font = ImageFont.load_default()
    
    # Word wrap the quote
    max_width = width - 100  # Leave 50px margin on each side
    words = quote.split()
    lines = []
    current_line = []
    
    for word in words:
        current_line.append(word)
        line_text = ' '.join(current_line)
        bbox = draw.textbbox((0, 0), line_text, font=font)
        line_width = bbox[2] - bbox[0]
        
        if line_width > max_width:
            current_line.pop()
            lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # Calculate total height of text
    line_height = 60
    total_text_height = len(lines) * line_height
    
    # Start position (centered vertically)
    y_start = (height - total_text_height) // 2
    
    # Draw each line
    for i, line in enumerate(lines):
        y = y_start + (i * line_height)
        
        # Get text bbox for centering horizontally
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        
        draw.text((x, y), line, font=font, fill=text_color)
    
    # Save the image
    image.save(image_path)
    return image_path

def post_to_linkedin(image_path, quote):
    """
    Post the quote image to LinkedIn
    """
    access_token = os.getenv('LINKEDIN_ACCESS_TOKEN')
    user_id = os.getenv('LINKEDIN_USER_ID')
    
    if not access_token or not user_id:
        print("Error: LINKEDIN_ACCESS_TOKEN or LINKEDIN_USER_ID not set in GitHub Secrets")
        return False
    
    try:
        # Initialize upload
        upload_url = "https://www.linkedin.com/rest/images?action=initializeUpload"
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        response = requests.post(upload_url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to initialize upload: {response.text}")
            return False
        
        upload_data = response.json()
        upload_url_final = upload_data['value']['uploadMechanism']['com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest']['uploadUrl']
        image_asset = upload_data['value']['image']
        
        # Upload image
        with open(image_path, 'rb') as f:
            image_data = f.read()
        
        upload_headers = {'Content-Type': 'image/png'}
        upload_response = requests.put(upload_url_final, data=image_data, headers=upload_headers)
        
        if upload_response.status_code not in [200, 201]:
            print(f"Failed to upload image: {upload_response.text}")
            return False
        
        # Create post with image
        post_url = "https://www.linkedin.com/rest/posts"
        post_headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json',
            'LinkedIn-Version': '202401'
        }
        
        post_data = {
            "author": f"urn:li:person:{user_id}",
            "commentary": f"{quote}\n\n#BusinessQuote #Leadership #Management #Success #DailyInsight",
            "visibility": "PUBLIC",
            "distribution": {
                "feedDistribution": "MAIN_FEED",
                "targetEntities": [],
                "thirdPartyDistributionChannels": []
            },
            "content": {
                "media": {
                    "id": image_asset
                }
            },
            "lifecycleState": "PUBLISHED"
        }
        
        post_response = requests.post(post_url, json=post_data, headers=post_headers)
        
        if post_response.status_code in [200, 201]:
            print(f"✅ Successfully posted quote to LinkedIn!")
            return True
        else:
            print(f"Failed to create post: {post_response.text}")
            return False
            
    except Exception as e:
        print(f"Error posting to LinkedIn: {str(e)}")
        return False

def main():
    """Main execution function"""
    print(f"Starting LinkedIn Quote Automation - {datetime.now()}")
    
    # Select a random quote
    quote = random.choice(QUOTES)
    print(f"Selected quote: {quote}")
    
    # Generate image
    print("Generating quote image...")
    image_path = generate_quote_image(quote)
    print(f"Image generated: {image_path}")
    
    # Post to LinkedIn
    print("Posting to LinkedIn...")
    success = post_to_linkedin(image_path, quote)
    
    if success:
        print("✅ Automation completed successfully!")
    else:
        print("❌ Automation failed!")
    
    # Cleanup
    if os.path.exists(image_path):
        os.remove(image_path)

if __name__ == "__main__":
    main()
