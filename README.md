# Name Gender & Age Guesser

Interactive Flask web application that guesses someone's gender and age based on their name using public APIs. Fun and educational project combining multiple APIs.

## Features

- **Name Gender Prediction**: Uses Genderize API to predict gender from names
- **Age Estimation**: Uses Agify API to estimate age from names
- **API Integration**: Demonstrates working with multiple external APIs
- **Dynamic Routes**: URL-based name parameter
- **Template Rendering**: Beautiful results display page
- **Form Input**: Interactive name lookup
- **API Caching**: Efficient API usage

## How to Use

1. **Install Flask**: `pip install flask requests`

2. **Run server**: `python main.py`

3. **Open browser**: Navigate to `http://localhost:5000`

4. **Enter a name**: Type any name to guess gender and age

5. **View results**: See predictions on results page

## File Structure

```
day57/
├── main.py              # Flask application
└── templates/
    ├── index.html       # Home/input page
    ├── guess_page.html  # Results page
    └── blog.html        # Blog page (optional)
```

## Requirements

- Python 3.x
- Flask
- requests

## Installation

```bash
pip install flask requests
```

## APIs Used

### Genderize.io

- **Endpoint**: <https://api.genderize.io?name={name}>
- **Returns**: Gender (male/female/unknown), probability, count
- **Rate Limit**: 1000 requests/day free tier
- **No authentication**: Public API

Response format:

```json
{
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "count": 234567
}
```

### Agify.io

- **Endpoint**: <https://api.agify.io?name={name}>
- **Returns**: Age (estimated), count of samples
- **Rate Limit**: 1000 requests/day free tier
- **No authentication**: Public API

Response format:

```json
{
    "name": "john",
    "age": 45,
    "count": 123456
}
```

## Flask Routes

### Home Page

```python
@app.route('/')
def home():
    date = datetime.datetime.now().year
    return render_template("index.html", year=date)
```

### Name Guess Route

```python
@app.route('/guess/<name>')
def name_guess(name):
    genderize_response = requests.get(f"https://api.genderize.io?name={name}").json()
    gender = genderize_response['gender']
    
    agify_response = requests.get(f"https://api.agify.io?name={name}").json()
    age = agify_response['age']
    
    return render_template("guess_page.html", name=name, age=age, gender=gender)
```

## HTML Templates

### Index Page (Input)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Name Guesser</title>
</head>
<body>
    <h1>What gender and age are you?</h1>
    <form>
        <input type="text" name="name" placeholder="Enter a name">
        <button type="submit">Guess!</button>
    </form>
    <footer>© {{ year }}</footer>
</body>
</html>
```

### Guess Page (Results)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Results</title>
</head>
<body>
    <h1>I think {{ name }} is</h1>
    <h2>Gender: {{ gender }}</h2>
    <h2>Age: {{ age }}</h2>
    <a href="/">Try another name</a>
</body>
</html>
```

## How It Works

1. User visits home page
2. Enters a name and submits form
3. Flask route receives name from URL
4. Application makes request to Genderize.io API
5. Application makes request to Agify.io API
6. Results parsed and passed to template
7. Results page rendered with predictions
8. User can try another name

## Customization

### Add Nationality Prediction

Use Nationalize.io API:

```python
@app.route('/guess/<name>')
def name_guess(name):
    # ... existing code ...
    
    nationality_response = requests.get(f"https://api.nationalize.io?name={name}").json()
    nationality = nationality_response['country'][0]
    
    return render_template("guess_page.html", 
                         name=name, 
                         age=age, 
                         gender=gender,
                         nationality=nationality)
```

### Add Confidence Scores

Display API confidence levels:

```python
gender_probability = genderize_response['probability']
age_count = agify_response['count']  # Number of samples
```

### Enhanced Results Display

```html
<div class="results">
    <h2>{{ name.title() }}</h2>
    <p>Gender: <strong>{{ gender.upper() }}</strong></p>
    <p>Estimated Age: <strong>{{ age }}</strong></p>
    <p>Confidence: {{ probability * 100 }}%</p>
</div>
```

## Error Handling

```python
@app.route('/guess/<name>')
def name_guess(name):
    try:
        genderize_response = requests.get(
            f"https://api.genderize.io?name={name}",
            timeout=5
        ).json()
        
        if genderize_response.get('error'):
            return "Invalid name", 400
            
        gender = genderize_response['gender']
        # ... rest of code ...
    except requests.exceptions.RequestException:
        return "API error, try again", 500
```

## Performance Tips

1. **Cache Results**: Store previous lookups

   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def get_age(name):
       response = requests.get(f"https://api.agify.io?name={name}")
       return response.json()
   ```

2. **Rate Limiting**: Handle API limits

   ```python
   import time
   time.sleep(0.1)  # Add delay between requests
   ```

3. **Batch Requests**: Get multiple predictions efficiently

## Accuracy Notes

- **Gender**: Probability varies by name frequency
- **Age**: Based on user submissions, may be inaccurate
- **Limitations**: Doesn't work for very unique names
- **Database**: APIs improve with more user data

## API Limitations

- Free tier: 1000 requests/day
- No authentication: Public endpoints
- No guaranteed accuracy
- Names are case-insensitive
- Non-ASCII characters handled

## Rate Limit Solutions

```python
# Check remaining requests (some APIs provide this)
remaining = int(response.headers.get('X-Rate-Limit-Remaining', 'Unknown'))

# Add backoff strategy
import time
from tenacity import retry, wait_exponential

@retry(wait=wait_exponential(multiplier=1, min=2, max=10))
def get_prediction(name):
    return requests.get(f"https://api.agify.io?name={name}").json()
```

## Testing

```python
def test_name_guess():
    response = client.get('/guess/john')
    assert response.status_code == 200
    assert b'john' in response.data
```

## URL Examples

- `/guess/alice` - Guess for name Alice
- `/guess/michael` - Guess for name Michael
- `/guess/ashley` - Guess for name Ashley
- `/guess/casey` - Guess for name Casey

## Interesting Observations

- Probability varies by name commonness
- More common names have higher accuracy
- Gender-neutral names show lower probability
- Age estimates vary widely by region
- API responses improve over time

## Deployment Considerations

- Monitor API rate limits
- Cache responses to reduce API calls
- Handle API downtime gracefully
- Add request timeouts
- Log API failures

## Future Enhancements

- Add nationality prediction
- Show probability scores
- Add history/favorites
- Search by age/gender (reverse lookup)
- Add more detailed results
- Integrate multiple prediction APIs
- Add charts and statistics

## Resources

- Genderize.io: <https://genderize.io/>
- Agify.io: <https://agify.io/>
- Nationalize.io: <https://nationalize.io/>
- Flask: <https://flask.palletsprojects.com/>

## Fun Facts

- Some names are extremely gendered
- Average age predictions help understand name trends
- APIs improve with database growth
- Same name can be different genders in different cultures
- Name popularity affects prediction accuracy

Guess away! 🔮
