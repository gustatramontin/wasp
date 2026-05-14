const fs = require('fs')
const input = fs.readFileSync('/dev/stdin', 'utf8').split('\n')
let cursor = 0

function next() {
  return input[cursor++]
}
// read lines till EOF
while(cursor < input.length) {
  const line = next()

  if (!line) break;

}
