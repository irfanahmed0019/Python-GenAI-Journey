# 💼 Application-Level Interview Questions

These questions are based on my first Generative AI project using Python, the Google GenAI SDK, Environment Variables, APIs, and Rich.

---

# 🟢 Easy Level

---

## 1. Why did you use a `.env` file instead of writing the API key directly in your code?

### Answer

I used a `.env` file to keep sensitive information separate from the source code. This prevents accidentally exposing the API key on GitHub and makes it easy to use different API keys for different environments without changing the code.

---

## 2. If someone clones your GitHub repository, will your chatbot work immediately?

### Answer

No.

The `.env` file is not uploaded to GitHub because it contains secrets. The user must create their own `.env` file and add their own Gemini API key before running the application.

---

## 3. Why did you use the Google GenAI SDK instead of making HTTP requests manually?

### Answer

The SDK simplifies development. It automatically handles authentication, request formatting, sending requests, parsing responses, and error handling. This allows me to focus on building the application instead of networking.

---

## 4. Why did you use Rich?

### Answer

Rich improves the terminal interface by rendering Markdown, colors, and formatted text, making the chatbot's responses much easier to read.

---

## 5. What happens if the internet connection is lost?

### Answer

The SDK cannot communicate with Google's servers, so the request fails. My application catches the exception and displays an error message instead of crashing.

---

# 🟡 Medium Level

---

## 6. Suppose the API key becomes invalid. What happens?

### Answer

The request sent to Google's API will fail with an authentication error. The SDK raises an exception, which my program catches and displays to the user.

---

## 7. How would you improve this chatbot if multiple users wanted to use it simultaneously?

### Answer

The current chatbot is a command-line application for a single user.

For multiple users, I would:

- Build a web application using Flask or Django
- Maintain separate sessions for each user
- Deploy the application on a cloud server
- Store conversation history if needed

---

## 8. Why shouldn't the API key be stored inside Git?

### Answer

Git stores the complete project history.

Even if the key is deleted later, it can still exist in previous commits.

If someone finds the repository, they may access and misuse the key.

---

## 9. Suppose Google changes the API endpoint. What changes would you make?

### Answer

If I use the official SDK, very little code changes.

Usually, updating the SDK is enough because Google maintains compatibility inside the SDK.

---

## 10. Your chatbot suddenly becomes very slow. What could be the reasons?

### Answer

Possible reasons include:

- Slow internet
- High server load
- Large prompt size
- API rate limiting
- Large AI model
- Temporary cloud issues

I would first identify where the delay occurs before optimizing.

---

# 🟠 Hard Level

---

## 11. If you had to build ChatGPT yourself, what additional components would you need besides your chatbot?

### Answer

I would need:

- User authentication
- Database
- Conversation history
- Session management
- Frontend interface
- Backend server
- Streaming responses
- Logging
- Rate limiting
- Monitoring
- Security
- Deployment infrastructure

My current chatbot only demonstrates communication with an LLM.

---

## 12. Your API quota has been exhausted. What would you do?

### Answer

Possible solutions include:

- Wait until the quota resets
- Upgrade the API plan
- Cache repeated responses
- Reduce unnecessary API calls
- Optimize prompts
- Use a fallback model if available

---

## 13. How would you reduce API costs?

### Answer

I would:

- Send shorter prompts
- Limit response length
- Cache repeated responses
- Remove unnecessary conversation history
- Choose a smaller model when appropriate
- Avoid duplicate requests

---

## 14. If the chatbot starts giving incorrect answers, where would you investigate first?

### Answer

I would check:

- The prompt
- Model selection
- API response
- User input
- Conversation context
- Temperature or generation settings
- Any recent code changes

Then I would reproduce the issue before making changes.

---

## 15. How would you secure this application before deployment?

### Answer

I would:

- Store secrets securely (not in source code)
- Use HTTPS
- Validate user input
- Add authentication
- Limit API requests
- Log errors securely
- Monitor API usage
- Keep dependencies updated

---

# 🔴 Expert Level

---

## 16. Suppose one million users use your chatbot simultaneously. What problems would occur?

### Answer

Challenges include:

- High API costs
- Rate limiting
- Increased server load
- Scaling backend infrastructure
- Managing user sessions
- Database performance
- Monitoring and logging
- Ensuring low response latency

A scalable architecture with load balancing and cloud infrastructure would be required.

---

## 17. If Google released a newer Gemini model tomorrow, how would you migrate your application?

### Answer

I would:

- Read the official documentation
- Verify compatibility with the SDK
- Update the model name
- Test functionality
- Compare quality and latency
- Deploy after successful testing

---

## 18. If the SDK didn't exist, how would your chatbot communicate with Gemini?

### Answer

I would manually:

- Create HTTP requests
- Add authentication headers
- Send JSON payloads
- Receive JSON responses
- Handle status codes
- Parse responses
- Implement retry logic
- Handle network errors

The SDK automates these tasks.

---

## 19. What is the biggest weakness of your current chatbot?

### Answer

The chatbot is a basic CLI application.

It lacks:

- Conversation memory
- User authentication
- Persistent chat history
- Streaming responses
- File upload support
- Web interface
- Deployment
- Database integration

These features would make it production-ready.

---

## 20. If you had one week to improve this project, what would you build?

### Answer

I would add:

- Flask or Django web interface
- User login
- Chat history stored in a database
- Streaming responses
- Dark/light mode
- Multiple Gemini model selection
- File upload support
- Better error handling
- Docker support
- Cloud deployment

These improvements would transform it from a learning project into a real-world application.

---

# 🎯 Interview Tip

For application-level interviews, don't stop at explaining **what** a technology is. Explain **why you chose it**, **what problem it solves**, **what could go wrong**, and **how you would improve it**. That demonstrates practical understanding rather than memorization.
