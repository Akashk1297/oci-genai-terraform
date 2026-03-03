from langchain_community.chat_models import ChatOCIGenAI
from langchain_core.prompts import ChatPromptTemplate
import os
import oci
from oci.generative_ai_inference import GenerativeAiInferenceClient

# variables
config = oci.config.from_file(profile_name='DEFAULT')
# local path to users oci config file
security_token_file='path-to-oci-config-file'
token_file = config['security_token_file']
token= None
region = 'us-ashburn-1'
# directory where Terraform code is present locally
dir_path = 'local-path'

with open(token_file, 'r') as f:
    token = f.read()

private_key = oci.signer.load_private_key_from_file(config['key_file'])
signer= oci.auth.signers.SecurityTokenSigner(token,private_key)
client = oci.identity.Identityclient({'region':region},signer=signer)
result = client.list_region_subscriptions(config['tenancy'])

config_dict = {
    'tenancy': config['tenancy'],
    'region': region
}

generative_ai_client = GenerativeAiInferenceClient(
    config=config_dict,
    signer=signer,
    service_endpoint="replace here"
)

# Define the chat model
chat = ChatOCIGenAI(
    model_id="<your model id>",
    service_endpoint="<your service end point>",
    compartment_id="<your compartment id>",
    model_kwargs={"temperature": 0, "max_tokens": 2000, "top_k": 40},
    is_stream=False,
    provider = "meta",
    client=generative_ai_client
)

# read files from the provided local path
def collect_code(dir_path):
    code = ""
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file.endswith('.tf','.tfvars','.tf.json','.hcl','.tfstate','.tfstate.backup'):
                file_path = os.path.join(root,file)
                try:
                    with open(file_path,'r',encoding='utf-8') as f:
                        code +=f"# File: {file_path}\n{f.read()}\n\n"
                except Exception as e:
                    code +=f"# File: {file_path} - Error reading: {e}\n\n"

    return code

# 2. Create a prompt template
template = """
You are a helpful assistant. Here is the code from the directory:
{code}
Suggest improvements on the code based on the question.
Question: {question}
"""

# 3. Run the chain with your input
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | chat
code_contents = collect_code(dir_path)

response = chain.invoke({"question": "Analyze the code and look for bugs, issues, defects, compliance violations and also suggest improvements as necessary."})    
print(response.content)