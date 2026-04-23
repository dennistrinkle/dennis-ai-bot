from google.genai import types
from .get_files_info import schema_get_files_info
from .get_file_content import schema_get_file_content
from .write_file_content import schema_write_file
from .run_python_file import schema_run_python_file

# This variable MUST be here for 'from functions.call_function import available_functions' to work
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ],
)

def call_function(function_call, function_map, verbose=False):
    function_name = function_call.name or ""

    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" -Calling function: {function_name}")

    # 1. Handle Missing Functions
    if function_name not in function_map:
        return types.Content(
            role="tool", 
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # 2. Prepare Arguments
    args = dict(function_call.args) if function_call.args else {}

    # Global default for directory-based tools
    if "working_directory" not in args:
        args["working_directory"] = "./calculator"

    if function_name == "get_files_info" and "directory" not in args:
        args["directory"] = "."

    # 3. Execute with Error Catching
    try:
        function_to_call = function_map[function_name]
        function_result = function_to_call(**args)
    except Exception as e:
        # Catch errors inside the tool (e.g., FileNotFoundError) 
        # so the entire bot doesn't crash.
        function_result = f"Error executing tool: {str(e)}"

    # 4. Return formatted response
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )
