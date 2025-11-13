echo qual pacote voce quer verificar?
read nome_pacote
n=$(dpkg -l | grep $nome_pacote)
if [[ $n != $n ]]
then
apt install $n
else
echo Voce ja tem esse programa
fi