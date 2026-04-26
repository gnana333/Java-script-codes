const readline = require('readline');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

rl.question("Enter the number: ", function(input) {
  const num = parseInt(input);

  if (num > 1) {
    let isPrime = true;

    for (let i = 2; i < num; i++) {
      if (num % i === 0) {
        isPrime = false;
        break;
      }
    }

    if (isPrime) {
      console.log("It's a Prime Number");
    } else {
      console.log("It's not a Prime Number");
    }
  } else {
    console.log("It's not a Prime Number");
  }

  rl.close();
});
