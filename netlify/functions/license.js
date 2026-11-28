const headers = {
  "Content-Type": "application/json",
  "apikey": process.env.SUPABASE_SERVICE_ROLE_KEY,
  "Authorization": `Bearer ${process.env.SUPABASE_SERVICE_ROLE_KEY}`
};

exports.handler = async (event) => {
  if (event.httpMethod !== "POST") {
    return {
      statusCode: 405,
      body: JSON.stringify({ error: "Method not allowed" })
    };
  }

  try {
    const { action, license_key, device_id } = JSON.parse(event.body || "{}");

    if (!license_key || !device_id ||
        !["activate", "verify"].includes(action)) {
      return {
        statusCode: 400,
        body: JSON.stringify({ error: "Invalid request" })
      };
    }

    const base = process.env.SUPABASE_URL.replace(/\/$/, "");
    const url = `${base}/rest/v1/licenses?license_key=eq.${encodeURIComponent(license_key)}&select=id,status,device_id,product_tier&limit=1`;

    const response = await fetch(url, { headers });
    if (!response.ok) throw new Error("Database request failed");

    const licenses = await response.json();
    const license = licenses[0];

    if (!license || license.status !== "active") {
      return {
        statusCode: 403,
        body: JSON.stringify({ valid: false, error: "Invalid license" })
      };
    }

    if (action === "verify") {
      return {
        statusCode: 200,
        body: JSON.stringify({
          valid: license.device_id === device_id,
          product_tier: license.product_tier
        })
      };
    }

    if (license.device_id && license.device_id !== device_id) {
      return {
        statusCode: 403,
        body: JSON.stringify({
          valid: false,
          error: "License already activated on another device"
        })
      };
    }

    if (!license.device_id) {
      const updateUrl =
        `${base}/rest/v1/licenses?id=eq.${license.id}&device_id=is.null`;

      const update = await fetch(updateUrl, {
        method: "PATCH",
        headers: { ...headers, "Prefer": "return=representation" },
        body: JSON.stringify({
          device_id,
          activated_at: new Date().toISOString()
        })
      });

      if (!update.ok) throw new Error("Activation failed");

      const updated = await update.json();

      if (updated.length === 0) {
        return {
          statusCode: 409,
          body: JSON.stringify({
            valid: false,
            error: "Activation conflict. Try again."
          })
        };
      }
    }

    return {
      statusCode: 200,
      body: JSON.stringify({
        valid: true,
        product_tier: license.product_tier
      })
    };

  } catch (error) {
    return {
      statusCode: 500,
      body: JSON.stringify({ error: "Server error" })
    };
  }
};
