#!/bin/bash

echo "================================================================"

cat <<'EOF'

 ███████████                                        
░░███░░░░░███                                       
 ░███    ░███  ██████   ████████   ██████  ████████ 
 ░██████████  ░░░░░███ ░░███░░███ ███░░███░░███░░███
 ░███░░░░░░    ███████  ░███ ░███░███████  ░███ ░░░ 
 ░███         ███░░███  ░███ ░███░███░░░   ░███     
 █████       ░░████████ ░███████ ░░██████  █████    
░░░░░         ░░░░░░░░  ░███░░░   ░░░░░░  ░░░░░     
                        ░███                        
                        █████                       
                       ░░░░░                                                              
                                                                                               
================================================================

O Paper CLI é um sistema de busca de papers, artigos, pesquisadores e programas de graduação e pós graduação. 
Sua inteface é de linha de comando que o usuário usa linguagem natural para fazer a busca e receber descrições detalhadas.

A motivação do projeto é para resolver uma dor muito comum de pesquisadores e estudantes nas suas pesquisas, 
passando por interfaces descentralizadas para buscar pesquisadores, artigos e programas de graduação e pós, 
com cada uma delas tendo um protocolo de busca diferente, exigindo muito tempo e dores de cabeça como abstracts que não refletem exatamente o tópico, 
a idéia é centralizando tudo e colocar em uma interface bem mais simples de linguagem natural além de dissecar bem as informações sobre.  

================================================================
Instalando Paper...

EOF


pip install -e .

cat <<'EOF'

================================================================

Projeto realizado por:
- Luís Renato Freitas de Almeida
- Nicolas Arthur Raulino Oliveira

Paper instalado com sucesso!
Se precisar de ajuda com o Paper, use o comando: paper --help

Você pode iniciar o Paper pesquisando por exemplo: paper search "machine learning"  
EOF
