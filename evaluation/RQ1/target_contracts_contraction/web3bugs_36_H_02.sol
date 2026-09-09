pragma solidity =0.8.7;

contract Basket is ERC20Upgradeable {
    uint256 public constant ONE_YEAR = 365.25 days;
    uint256 private constant BASE = 1e18;

    address public publisher;
    uint256 public licenseFee;

    IFactory public factory;
    address public auction;

    uint256 public ibRatio;

    uint256 public lastFee;

    event NewIBRatio(uint256 ibRatio);
    event Burned(address indexed _from, uint256 _amount);

    modifier onlyAuction() {
        require(msg.sender == address(auction));
        _;
    }

    function handleFees() private {
        if (lastFee == 0) {
            lastFee = block.timestamp;
        } else {
            uint256 startSupply = totalSupply();

            uint256 timeDiff = (block.timestamp - lastFee);
            uint256 feePct = timeDiff * licenseFee / ONE_YEAR;
            uint256 fee = startSupply * feePct / (BASE - feePct);

            _mint(publisher, fee * (BASE - factory.ownerSplit()) / BASE);
            _mint(Ownable(address(factory)).owner(), fee * factory.ownerSplit() / BASE);
            lastFee = block.timestamp;

            uint256 newIbRatio = ibRatio * startSupply / totalSupply();
            ibRatio = newIbRatio;

            emit NewIBRatio(ibRatio);
        }
    }

    function auctionBurn(uint256 amount) onlyAuction external {
        handleFees();

        _burn(msg.sender, amount);

        emit Burned(msg.sender, amount);
    }
}
