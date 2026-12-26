pragma solidity ^0.8.0;
contract Vault {
    function who(bytes32 h, uint8 v, bytes32 r, bytes32 s) public pure returns (address) {
        return ecrecover(h, v, r, s);
    }
}