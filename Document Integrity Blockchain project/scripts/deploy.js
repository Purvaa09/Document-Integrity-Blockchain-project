
const hre = require("hardhat");
const fs = require("fs");
const path = require("path");

async function main() {
    console.log("Deploying Document Verification Contract...");

    const DocumentVerification =
        await hre.ethers.getContractFactory("DocumentVerification");

    const contract = await DocumentVerification.deploy();
    await contract.waitForDeployment();

    const address = await contract.getAddress();

    console.log("Contract deployed successfully!");
    console.log("Contract Address:", address);

    const artifact = await hre.artifacts.readArtifact("DocumentVerification");

    const output = {
        address: address,
        abi: artifact.abi
    };

    const outputPath = path.join(__dirname, "../blockchain/contract.json");

    fs.writeFileSync(outputPath, JSON.stringify(output, null, 2));

    console.log("Contract details saved to blockchain/contract.json");
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
