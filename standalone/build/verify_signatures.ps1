param(
    [Parameter(Mandatory)][string]$Publisher,
    [Parameter(Mandatory)][string[]]$Paths
)
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($Publisher)) {
    throw 'Configure the expected publisher name.'
}
foreach ($path in $Paths) {
    $signature = Get-AuthenticodeSignature -LiteralPath $path
    if ($signature.Status -ne 'Valid' -or !$signature.TimeStamperCertificate) {
        throw "Expected a trusted timestamped Authenticode signature on $path; status $($signature.Status)."
    }
    $name = $signature.SignerCertificate.GetNameInfo(
        [System.Security.Cryptography.X509Certificates.X509NameType]::SimpleName, $false
    )
    if ($name -cne $Publisher) {
        throw "Expected publisher '$Publisher' on $path, received '$name'."
    }
    Write-Host "Verified trusted publisher and timestamp on $path."
}
