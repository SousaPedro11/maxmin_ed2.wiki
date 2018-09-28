# INSTALAÇÃO DOS RECURSOS UTILIZADOS
## JAVA, ECLIPSE
1. Baixe o Eclipse Photon e/ou Java JDK dos links presentes lá no final.
2. De preferencia crie uma pasta na raiz do sistema para instalação do Eclipse<br /> Ex: *C:\\Desenvolvimento* (opcional).
3. Instale o Oracle Java SDK no diretório de sua preferência, mas recomendo instalar na padrão do sistema.
4. Descompacte e copie o diretório do eclipse para a pasta de sua escolha (recomendo na *C:\\Desenvolvimento*).

## TESTNG
1. No Eclipse clique em *Help > Install New Software*.
2. No campo Work With cole o link <http://beust.com/eclipse> e clique em *add*.
3. Insira o nome TestNG, clique *Ok*.
4. Espere carregar e assim que aparecer o TestNG, marque-o e clique em *next*.
5. Clique em *next* até aparecer para aceitar licenças, aceite e clique em *finish*.
6. Após iniciada a instalação poderá aparecer uma janela Security Warning, clique em *Install Anyway* e espere a instalação terminar.
7. Quando for terminada o eclipse pedirá para ser reiniciado, reinicie-o.
9. Ao ser aberto novamente o TestNG já poderá ser utilizado.

+ Após instalar os programas devemos configurar o ambiente.

# CONFIGURAÇÃO DO AMBIENTE

1. É necessário criar variáveis de sistema e amiente, para ter acesso a essas configuraçães:
 *Win(*<img src="http://www.rw-designer.com/icon-image/7665-256x256x8.png"  width="15" height="15">)*+Pause Break > Configurações Avançadas do Sistema > Variáveis de Ambiente*.
2. Crie ou edite a **Variável de Usuário** Path adicionando o caminho para *\bin* do Java JDK.<br /> Ex: *C:\Program Files\Java\jdk1.8.0_144\bin*
3. Crie a **Variável de Sistema** *JAVA*\_*HOME* adicionando o caminho da pasta do Java JDK.<br /> Ex: *C:\Program Files\Java\jdk1.8.0_144*
4. Edite a **Variável de Sistema** *Path* adicionando as linhas: *%JAVA*\_*HOME%\bin*.
5. Clique *OK* nas janelas para validar as configurações.
6. Agora devemos testar se funcionou.
7. Pressione *Win(*<img src="http://www.rw-designer.com/icon-image/7665-256x256x8.png"  width="15" height="15">)*+R* , digite *cmd* e aperte *enter* para abrir o Prompt.
8. No CMD digite *java -version* e aperte *enter*.
9. Se o ambiente foi configurado com sucesso, aparecerá: Openjdk Version, Openjdk Runtime Enviroment e Openjdk Server VM.

# LINKS EXTERNOS
## DOWNLOADS
+ [Eclipse Photon EE](http://www.eclipse.org/downloads/packages/eclipse-ide-java-ee-developers/photonr)

+ [Oracle Java 8](http://www.oracle.com/technetwork/pt/java/javase/downloads/jdk8-downloads-2133151.html)

## GUIAS E DOCUMENTAÇÃO
+ [Java SE 8 - Documentation](https://docs.oracle.com/javase/8/javase-books.htm)

+ [Eclipse Phothon - Help](http://help.eclipse.org/photon/index.jsp)

+ [TestNG - Documentation](http://testng.org/doc/documentation-main.html)
