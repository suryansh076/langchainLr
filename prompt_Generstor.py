from langchain_core.prompts import PromptTemplate


template = PromptTemplate(template="""
hello {Name} where do you live {Plce}
""", input_variables =['Name','Plce']
                          )
template.save('prompt.json')