set -u
cd empty
for arm in b0 b1 b2 b3; do
start=$(date +%s%N); timeout 45 omp --no-tools --no-skills --no-rules --no-context-files --no-extensions --no-session --no-title --offline --model openrouter/liquid/lfm-3-1.7b:free --thinking minimal -p "$(cat ../$arm.prompt)" < /dev/null > ../batches/$arm.txt 2> ../batches/$arm.err
echo "$arm $?" >> ../batches/status
echo $(( $(date +%s%N) - start )) > ../batches/$arm.ns
done
