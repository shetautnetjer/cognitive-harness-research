set -u
cd empty
for arm in plain python cpp rattle; do
start=$(date +%s%N); timeout 45 omp --no-tools --no-skills --no-rules --no-context-files --no-extensions --no-session --no-title --offline --model openrouter/liquid/lfm-3-1.7b:free --thinking minimal -p "$(cat ../$arm.prompt)" < /dev/null > ../liquid/$arm.txt 2> ../liquid/$arm.err
echo "$arm $?" >> ../liquid/status
echo $(( $(date +%s%N) - start )) > ../liquid/$arm.ns
done
