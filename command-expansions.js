const subcommands={
git:"add am apply archive bisect branch bundle checkout cherry-pick clean clone commit config describe diff fetch format-patch gc grep init log merge mv notes pull push rebase reflog remote reset restore revert rm show sparse-checkout stash status submodule switch tag worktree",
docker:"attach build builder buildx commit config container cp create diff events exec export history image images import info inspect kill load login logout logs manifest network pause plugin port ps pull push rename restart rm rmi run save search secret service stack start stats stop system systemd tag top trust unpause update version volume wait compose",
kubectl:"api-resources api-versions apply attach auth autoscale certificate cluster-info completion config cordon cp create debug delete describe diff drain edit exec explain expose get kustomize label logs options patch port-forward proxy replace rollout run scale set taint top uncordon version wait",
npm:"access adduser audit bugs cache ci completion config dedupe deprecate diff dist-tag docs doctor edit exec explain explore find-dupes fund help hook init install install-ci-test install-test link login logout ls org outdated owner pack ping pkg prefix profile prune publish query rebuild repo restart root run sbom search shrinkwrap star stars start stop team test token uninstall unpublish unstar update version view",
cargo:"add bench build check clean clippy doc fetch fix fmt generate-key help info init install login logout metadata new package owner publish remove report rustc rustdoc search test tree uninstall update vendor verify yank",
apt:"autoremove autoclean build-dep changelog check clean download edit-sources full-upgrade-get-get install list moo policy purge reinstall remove search show source update upgrade",
pacman:"-D -F -Q -R -S -T -U -V -Y -h -Sc -Scc -Syu -Syy -Ss -Si -Qi -Ql -Qo -Qm -Qn -Qu -Qdt -Rns -Rs -U",
systemctl:"cat condrestart daemon-reexec daemon-reload default disable edit enable emergency get-default halt help isolate is-active is-enabled is-failed is-system-running kill list-dependencies list-jobs list-sockets list-timers list-units mask poweroff preset reboot reload reset-failed restart revert set-default show start status stop unmask",
pip:"cache check completion config debug download freeze help index inspect install list lock search show uninstall wheel",
gh:"alias api auth browse codespace gist gpg-key issue label org pr project release repo ruleset run search secret ssh-key status variable workflow",
terraform:"apply console destroy env fmt force-unlock get graph import init login logout output plan providers refresh show state taint test untaint validate version workspace",
aws:"acm apigateway athena autoscaling cloudformation cloudfront cloudwatch configure ec2 ecr ecs eks elb iam lambda logs rds route53 s3 secretsmanager sts",
gcloud:"auth beta builds components config compute container dataproc deployment-manager dns functions iam init logging projects run secrets services sql storage topic",
helm:"completion create dependency get history install lint list package plugin pull push registry repo rollback search show status template test uninstall upgrade verify version",
ansible:"ansible ansible-config ansible-console ansible-doc ansible-galaxy ansible-inventory ansible-playbook ansible-pull ansible-vault",
systemd:"analyze-analyze cat clean condition help is-active is-enabled is-failed list-dependencies list-jobs list-sockets list-timers list-units mask preset reboot reload restart set-default start status stop unmask",
redis-cli:"acl bgrewriteaof bgsave client cluster command config dbsize debug decr del eval evalsha exists expire flushall flushdb get getrange hget hgetall hset info incr keys lastsave lindex lrange lpush mget monitor multi ping publish quit rename role scan sadd save scard set setex shutdown slowlog smembers subscribe ttl type unlink unsubscribe xadd xread",
psql:"\\connect \\copy \\dt \\du \\l \\password analyze begin commit copy create database create index create schema create table delete describe drop database drop index drop schema drop table explain grant insert select set show vacuum",
sqlite3:".backup .bail .cd .changes .check .clone .databases .dbconfig .dump .echo .eqp .excel .exit .expert .explain .headers .help .import .indexes .limit .lint .load .log .mode .open .output .print .quit .read .restore .save .schema .separator .shell .show .stats .system .tables .testcase .timeout .timer .trace .version",
ffmpeg:"-formats -codecs -decoders -encoders -filters -devices -protocols -pix_fmts -sample_fmts -layouts -h -i -map -c:v -c:a -filter:v -filter:a -vf -af -ss -to -t -r -s -b:v -b:a -crf -preset -threads",
curl:"--anyauth --basic --cacert --cert --compressed --connect-timeout --cookie --cookie-jar --data --data-binary --fail --form --head --header --http1.1 --http2 --insecure --interface --json --location --max-time --negotiate --noproxy --output --proxy --range --remote-name --request --retry --silent --speed-limit --time-cond --upload-file --user --verbose --version",
ssh:"-A -a -C -D -E -F -G -I -J -L -M -N -O -o -p -Q -R -S -T -t -V -v -W -w -X -x -Y",
find:"-amin -anewer -atime -cmin -cnewer -ctime -delete -depth -empty -exec -false -follow -fstype -gid -group -iname -inum -ipath -iregex -links -maxdepth -mindepth -mmin -mtime -name -newer -nogroup -nouser -ok -path -perm -print -prune -regex -size -type -uid -user",
grep:"-A -a -B -b -C -c -color -E -e -F -f -h -H -i -l -L -m -n -o -P -q -r -s -v -w -x -Z",
ls:"-a -A --all -d -F -h -i -l -m -n -r -R -S -t -U -x -X --color --group-directories-first",
tar:"-A -c -d -f -h -j -J -k -l -m -p -P -r -t -u -v -w -x -z --delete --exclude --extract --file --list --strip-components",
git-config:"--add --bool --edit --file --get --get-all --global --list --local --name-only --replace-all --show-origin --system --unset --unset-all",
systemd-analyze:"blame critical-chain dump plot time verify security calendar cat condition"
};
const extras=[];
for(const [tool,verbs] of Object.entries(subcommands))for(const verb of verbs.split(/\s+/)){const name=tool+" "+verb;extras.push({name,category:"CLI subcommands",level:"indexed",description:"Reference syntax for "+tool+" "+verb+"; not executed by this simulator"});}
export const expandedCommandCatalogue=extras;