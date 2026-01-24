import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

def generate_content(client, messages):
  return client.models.generate_content(
    model = 'gemini-2.5-flash',
    contents = messages,
    config=types.GenerateContentConfig(
      tools=[available_functions],
      system_instruction=system_prompt,
      ),
  )


def main():
  load_dotenv()
  api_key = os.environ.get("GEMINI_API_KEY")
  if api_key == None:
    raise RuntimeError("cannot find api key")
  
  # command-line arg parser
  parser = argparse.ArgumentParser(description="Chatbot")
  parser.add_argument("user_prompt", type=str, help="User prompt")
  parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
  args = parser.parse_args()

  messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

  # ai call and response
  for i in range(20):
    client = genai.Client(api_key = api_key)
    response = generate_content(client, messages)
    if response.candidates:
      for candidate in response.candidates:
        messages.append(candidate.content)
    if response.usage_metadata == None:
      raise RuntimeError("failed API request")
    metadata = response.usage_metadata
    if args.verbose:
      print(f"User prompt: {args.user_prompt}\nPrompt tokens: {metadata.prompt_token_count}\nResponse tokens: {metadata.candidates_token_count}\n")
    if response.function_calls:
      function_results = []
      for function_call in response.function_calls:
        ## Call Function
        function_call_result = call_function(function_call)

        ## Handle function response error cases
        if function_call_result.parts == '':
          raise Exception("Error: Empty function result parts")
        if function_call_result.parts[0].function_response == None:
          raise Exception("Error: Empty function response property")
        if function_call_result.parts[0].function_response.response == None:
          raise Exception("Error: Empty response field in function response property")
        
        ## Print function responses
        function_results.append(function_call_result.parts[0])
        if args.verbose:
          print(f"-> {function_call_result.parts[0].function_response.response['result']}")
        messages.append(types.Content(role="user", parts=function_results))
    else:
      print(response.text)
      break
    if i == 20:
      print(f"maximum number of iterations reached. exiting program")
      exit(1)

  



if __name__ == "__main__":
    main()
